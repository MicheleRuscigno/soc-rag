"""
Fase 2 - Segmentazione (chunking) dei documenti SOC.
Legge i file Markdown in data/docs/, li divide in chunk coerenti con i paragrafi
(con dimensione massima MAX_CHARS e sovrapposizione OVERLAP) e salva il risultato
in data/chunks.json.
"""

import json
import re
from pathlib import Path

# Percorsi principali relativi alla radice del progetto
BASE_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = BASE_DIR / "data" / "docs"
OUTPUT_FILE = BASE_DIR / "data" / "chunks.json"

# Parametri di chunking
MAX_CHARS = 900
OVERLAP = 150
MIN_CHARS = 50


def get_overlap_tail(text: str, overlap: int) -> str:
    """Restituisce gli ultimi ~overlap caratteri di text senza spezzare una parola."""
    if overlap <= 0:
        return ""
    if len(text) <= overlap:
        return text.strip()

    tail = text[-overlap:]
    # Avanza fino al primo spazio o a capo per iniziare da una parola intera
    for i, ch in enumerate(tail):
        if ch in (" ", "\n"):
            cleaned = tail[i + 1 :].strip()
            if cleaned:
                return cleaned
            break

    return tail.strip()


def split_long_text(text: str, max_chars: int, overlap: int) -> list[str]:
    """Divide un testo più lungo di max_chars in pezzi con overlap, tagliando sugli spazi."""
    pieces = []
    start = 0
    text_len = len(text)

    while start < text_len:
        end = min(start + max_chars, text_len)

        # Se non siamo alla fine, cerchiamo l'ultimo spazio/a capo nella seconda metà
        # per evitare tagli a metà parola senza creare pezzi troppo corti
        if end < text_len:
            min_cut = start + max_chars // 2
            cut = max(text.rfind("\n", min_cut, end), text.rfind(" ", min_cut, end))
            if cut > start:
                end = cut

        piece = text[start:end].strip()
        if piece:
            pieces.append(piece)

        if end >= text_len:
            break

        # Arretra di `overlap` caratteri per il pezzo successivo, allineandosi a una parola
        next_start = max(start + 1, end - overlap)
        space_pos = text.find(" ", next_start, end)
        nl_pos = text.find("\n", next_start, end)
        candidates = [pos for pos in (space_pos, nl_pos) if pos != -1]
        if candidates:
            next_start = min(candidates) + 1

        # Protezione contro eventuali loop
        if next_start <= start:
            next_start = end

        start = next_start

    return pieces


def chunk_document(text: str) -> list[str]:
    """Divide il testo di un documento in chunk rispettando i paragrafi quando possibile."""
    # Separa il testo in paragrafi usando le righe vuote
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]

    raw_chunks = []
    current = ""

    for para in paragraphs:
        # Caso 1: il singolo paragrafo supera già MAX_CHARS (es. tabella lunga o blocco XML)
        if len(para) > MAX_CHARS:
            if current:
                if len(current) >= MIN_CHARS:
                    raw_chunks.append(current)
                    tail = get_overlap_tail(current, OVERLAP)
                    combined = f"{tail}\n\n{para}" if tail else para
                else:
                    # Se il testo accumulato è brevissimo (es. un titolo), lo uniamo al paragrafo
                    combined = f"{current}\n\n{para}"
            else:
                combined = para

            pieces = split_long_text(combined, MAX_CHARS, OVERLAP)
            raw_chunks.extend(pieces[:-1])
            current = pieces[-1] if pieces else ""
            continue

        # Caso 2: paragrafo normale (<= MAX_CHARS)
        if not current:
            current = para
        elif len(current) + 2 + len(para) <= MAX_CHARS:
            current = f"{current}\n\n{para}"
        elif len(current) < MIN_CHARS:
            # Evita di perdere un titolo o riga corta prima di un paragrafo molto lungo
            pieces = split_long_text(f"{current}\n\n{para}", MAX_CHARS, OVERLAP)
            raw_chunks.extend(pieces[:-1])
            current = pieces[-1] if pieces else ""
        else:
            # Chiude il chunk corrente e prepara il successivo con la sovrapposizione
            raw_chunks.append(current)
            available_overlap = MAX_CHARS - len(para) - 2
            if available_overlap >= 40:
                tail = get_overlap_tail(current, min(OVERLAP, available_overlap))
                current = f"{tail}\n\n{para}" if tail else para
            else:
                current = para

    if current:
        raw_chunks.append(current)

    # Scarta eventuali chunk vuoti o troppo brevi (< MIN_CHARS)
    return [c.strip() for c in raw_chunks if len(c.strip()) >= MIN_CHARS]


def main() -> None:
    """Legge i file in data/docs/, esegue il chunking e salva data/chunks.json."""
    md_files = sorted(DOCS_DIR.glob("*.md"))
    if not md_files:
        print(f"Nessun file .md trovato in {DOCS_DIR}")
        return

    all_chunks = []

    print(f"Avvio chunking di {len(md_files)} documenti in: {DOCS_DIR}\n")

    for md_path in md_files:
        raw_content = md_path.read_text(encoding="utf-8")
        lines = raw_content.splitlines()

        # Estrae l'URL dalla prima riga ("SOURCE_URL: <url>") e il corpo dal resto
        first_line = lines[0].strip() if lines else ""
        if first_line.startswith("SOURCE_URL: "):
            source_url = first_line.removeprefix("SOURCE_URL: ").strip()
            body = "\n".join(lines[1:]).strip()
        else:
            source_url = ""
            body = raw_content.strip()

        doc_chunks = chunk_document(body)
        stem = md_path.stem

        for idx, chunk_text in enumerate(doc_chunks):
            all_chunks.append(
                {
                    "chunk_id": f"{stem}__{idx:03d}",
                    "doc_name": md_path.name,
                    "source_url": source_url,
                    "text": chunk_text,
                }
            )

        print(f"- {md_path.name:<38} -> {len(doc_chunks):>3} chunk")

    # Salva tutti i chunk in data/chunks.json
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(
        json.dumps(all_chunks, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    # Statistiche globali
    lengths = [len(c["text"]) for c in all_chunks]
    avg_len = sum(lengths) / len(lengths) if lengths else 0

    print("\n--- RIEPILOGO CHUNKING ---")
    print(f"File salvato:        {OUTPUT_FILE}")
    print(f"Totale chunk:        {len(all_chunks)}")
    print(f"Lunghezza media:     {avg_len:.1f} caratteri")
    print(f"Lunghezza minima:    {min(lengths)} caratteri")
    print(f"Lunghezza massima:   {max(lengths)} caratteri")

    # Anteprima completa di 2 chunk di esempio (un Windows Event ID e un Playbook)
    win_sample = next(
        (c for c in all_chunks if c["doc_name"].startswith("win_event_") and c["chunk_id"].endswith("__001")),
        next((c for c in all_chunks if c["doc_name"].startswith("win_event_")), None),
    )
    playbook_sample = next(
        (c for c in all_chunks if c["doc_name"].startswith("playbook_") and c["chunk_id"].endswith("__001")),
        next((c for c in all_chunks if c["doc_name"].startswith("playbook_")), None),
    )

    for label, sample in [("ESEMPIO 1: WINDOWS EVENT ID", win_sample), ("ESEMPIO 2: PLAYBOOK", playbook_sample)]:
        if sample:
            print(f"\n================ {label} ================")
            print(f"chunk_id:   {sample['chunk_id']}")
            print(f"doc_name:   {sample['doc_name']}")
            print(f"source_url: {sample['source_url']}")
            print(f"lunghezza:  {len(sample['text'])} caratteri")
            print("--- testo ---")
            print(sample["text"])
            print("=============================================")


if __name__ == "__main__":
    main()
