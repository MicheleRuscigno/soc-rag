"""
CLI interattiva per la demo dal vivo di SOC-RAG.
Usa di default il modello leggero 'llama3.2:3b' (~2,6 GB RAM in Ollama) e top_k=3
per risposte rapide su CPU, con stampa immediata dei chunk e streaming parola per parola.
Permette di cambiare al volo motore ('mode'), modello ('model') e numero chunk ('topk').
"""

import time

print("Caricamento modelli in corso...", flush=True)

try:
    from step2_bm25 import build_bm25_index, load_chunks
    from step3_semantic import build_or_load_embeddings, load_embedding_model
    from step5_rag import answer_question, format_used_passages, retrieve_chunks
except ImportError:
    from src.step2_bm25 import build_bm25_index, load_chunks
    from src.step3_semantic import build_or_load_embeddings, load_embedding_model
    from src.step5_rag import answer_question, format_used_passages, retrieve_chunks

VALID_MODES = ("bm25", "semantic", "hybrid")
# Configurazione leggera e rapida per la demo live su portatile (CPU)
DEMO_LLM_MODEL = "llama3.2:3b"
DEMO_TOP_K = 3


def choose_mode() -> str:
    """Chiede all'utente la modalità di retrieval (default: hybrid)."""
    while True:
        raw = input("Scegli modalità [bm25 / semantic / hybrid] (Invio = hybrid): ").strip().lower()
        if not raw:
            return "hybrid"
        if raw in VALID_MODES:
            return raw
        print(f"Modalità non valida: '{raw}'. Inserisci bm25, semantic oppure hybrid.")


def main() -> None:
    """Avvia la sessione interattiva da riga di comando con streaming in tempo reale."""
    chunks = load_chunks()
    bm25 = build_bm25_index(chunks)
    emb_model = load_embedding_model()
    embeddings = build_or_load_embeddings(chunks, emb_model)

    llm_model = DEMO_LLM_MODEL
    top_k = DEMO_TOP_K
    print(f"\nSOC-RAG pronto ({len(chunks)} chunk caricati | LLM demo: {llm_model} | top_k: {top_k}).")
    mode = choose_mode()
    print(f"Attivo -> mode={mode} | model={llm_model} | top_k={top_k}")
    print("Comandi: 'mode <bm25|semantic|hybrid>', 'model <nome>', 'topk <numero>', oppure 'exit'.\n")

    while True:
        try:
            query = input(f"[{mode} | {llm_model} | k={top_k}] Domanda > ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nUscita dalla demo.")
            break

        if not query:
            continue

        if query.lower() in ("exit", "quit"):
            print("Uscita dalla demo.")
            break

        # Comando rapido per cambiare motore di retrieval durante la demo
        if query.lower().startswith("mode "):
            new_mode = query.split(maxsplit=1)[1].strip().lower()
            if new_mode in VALID_MODES:
                mode = new_mode
                print(f"Modalità cambiata in: {mode}\n")
            else:
                print(f"Modalità non valida: '{new_mode}'. Usa: bm25, semantic o hybrid.\n")
            continue

        # Comando rapido per cambiare modello Ollama al volo (es. 'model llama3.1:8b')
        if query.lower().startswith("model "):
            llm_model = query.split(maxsplit=1)[1].strip()
            print(f"Modello LLM cambiato in: {llm_model}\n")
            continue

        # Comando rapido per cambiare numero di chunk passati all'LLM (es. 'topk 5')
        if query.lower().startswith("topk "):
            raw_k = query.split(maxsplit=1)[1].strip()
            if raw_k.isdigit() and 1 <= int(raw_k) <= 10:
                top_k = int(raw_k)
                print(f"Numero chunk (top_k) cambiato in: {top_k}\n")
            else:
                print("Valore non valido: inserisci un intero tra 1 e 10 (es. 'topk 5').\n")
            continue

        t0 = time.perf_counter()

        # a) Retrieval istantaneo e stampa immediata dei chunk (< 0.1s)
        retrieved = retrieve_chunks(
            query=query,
            chunks=chunks,
            bm25=bm25,
            embeddings=embeddings,
            emb_model=emb_model,
            mode=mode,
            top_k=top_k,
        )
        print(f"\n--- Top {top_k} chunk recuperati (mode={mode}) ---")
        for rank, ch in enumerate(retrieved, start=1):
            print(f"  [{rank}] {ch['chunk_id']} | score={ch['score']} | {ch['source_url']}")

        # b) Generazione risposta in streaming parola per parola
        print(f"\n--- Risposta ({llm_model}) ---", flush=True)
        try:
            result = answer_question(
                query=query,
                chunks=chunks,
                bm25=bm25,
                embeddings=embeddings,
                emb_model=emb_model,
                mode=mode,
                top_k=top_k,
                llm_model=llm_model,
                stream=True,
                pre_retrieved=retrieved,
            )
        except Exception as exc:
            print(f"\n[ERRORE] Impossibile ottenere risposta da Ollama: {exc}")
            print(f"Verifica che Ollama sia attivo e che il modello '{llm_model}' sia scaricato (`ollama list`).\n")
            continue

        # c) Stampa del testo dei passaggi usati e del relativo link (Requisito A8 punto 3)
        print("\n--- Passaggi usati ---")
        print(format_used_passages(result["answer"], result["retrieved_chunks"]))

        elapsed = time.perf_counter() - t0
        print(f"--- Completato in {elapsed:.1f}s ---\n")


if __name__ == "__main__":
    main()
