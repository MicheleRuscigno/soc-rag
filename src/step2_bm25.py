"""
Fase 3A - Motore di ricerca lessicale con BM25 (BM25Okapi).
Carica i chunk da data/chunks.json, costruisce un indice lessicale pensato per
testi tecnici SOC (mantenendo intatti codici come T1059.001, lsass.exe, 4625)
e permette di cercare i chunk più rilevanti per una query.
"""

import json
import re
from pathlib import Path
from rank_bm25 import BM25Okapi

# Percorso del file JSON prodotto nella Fase 2
BASE_DIR = Path(__file__).resolve().parent.parent
CHUNKS_FILE = BASE_DIR / "data" / "chunks.json"

# Regex per token tecnici SOC: parole alfanumeriche con eventuali ., _ o - interni
TOKEN_PATTERN = re.compile(r"[a-z0-9]+(?:[._-][a-z0-9]+)*")


def tokenize(text: str) -> list[str]:
    """Converte in minuscolo ed estrae parole e codici tecnici SOC."""
    return TOKEN_PATTERN.findall(text.lower())


def load_chunks(path: Path = CHUNKS_FILE) -> list[dict]:
    """Legge data/chunks.json e restituisce la lista dei chunk."""
    return json.loads(path.read_text(encoding="utf-8"))


def build_bm25_index(chunks: list[dict]) -> BM25Okapi:
    """Tokenizza il campo 'text' di ogni chunk e costruisce l'indice BM25Okapi."""
    tokenized_corpus = [tokenize(chunk["text"]) for chunk in chunks]
    return BM25Okapi(tokenized_corpus)


def search_bm25(query: str, chunks: list[dict], bm25: BM25Okapi, top_k: int = 5) -> list[dict]:
    """Cerca i top_k chunk più rilevanti per la query usando l'indice BM25."""
    query_tokens = tokenize(query)
    scores = bm25.get_scores(query_tokens)

    # Ordina gli indici dei chunk per punteggio decrescente e prende i primi top_k
    top_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:top_k]

    results = []
    for idx in top_indices:
        chunk = chunks[idx]
        results.append(
            {
                "chunk_id": chunk["chunk_id"],
                "doc_name": chunk["doc_name"],
                "source_url": chunk["source_url"],
                "score": round(float(scores[idx]), 4),
                "text": chunk["text"],
            }
        )

    return results


if __name__ == "__main__":
    chunks = load_chunks()
    bm25 = build_bm25_index(chunks)
    print(f"Indice BM25 costruito su {len(chunks)} chunk.\n")

    test_queries = [
        "What does Windows Event ID 4625 indicate?",
        "An attacker stole a user session cookie to bypass MFA, how do I respond?",
    ]

    for i, query in enumerate(test_queries, start=1):
        print(f"=== QUERY {i}: {query} ===")
        results = search_bm25(query, chunks, bm25, top_k=5)
        for rank, res in enumerate(results, start=1):
            preview = res["text"][:120].replace("\n", " ")
            print(f"{rank}. [{res['chunk_id']}] (score={res['score']:.4f}) -> {preview}...")
        print()
