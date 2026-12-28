"""
Fase 4 - Composizione del contesto e generazione della risposta (RAG completo).
Collega i motori di retrieval (BM25, Semantico, Ibrido RRF) a un LLM locale
esposto via Ollama tramite interfaccia OpenAI-compatibile.
"""

import re
from openai import OpenAI

try:
    from step2_bm25 import build_bm25_index, load_chunks, search_bm25
    from step3_semantic import (
        build_or_load_embeddings,
        load_embedding_model,
        search_semantic,
    )
    from step4_hybrid import search_hybrid
except ImportError:
    from src.step2_bm25 import build_bm25_index, load_chunks, search_bm25
    from src.step3_semantic import (
        build_or_load_embeddings,
        load_embedding_model,
        search_semantic,
    )
    from src.step4_hybrid import search_hybrid

# Configurazione client OpenAI-compatibile verso Ollama in locale
OLLAMA_BASE_URL = "http://localhost:11434/v1"
OLLAMA_API_KEY = "ollama"
DEFAULT_LLM_MODEL = "llama3.1:8b"
# Limite massimo di token in risposta per risposte concise e tempi rapidi su CPU
DEFAULT_MAX_TOKENS = 300

# Prompt di sistema rigoroso per evitare allucinazioni e imporre le citazioni
SYSTEM_PROMPT = """You are a precise technical assistant for Security Operations Center (SOC) analysts.

Follow these strict rules:
1. Answer the user's question using EXCLUSIVELY the information contained in the provided context passages.
2. If the provided context does not contain enough information to answer the question reliably, reply clearly with:
   "I cannot answer this based on the provided documents."
   Do NOT use external knowledge, do NOT guess, and do NOT fabricate facts or mitigation steps.
3. For every important claim, cite the supporting passage number in square brackets (e.g., [1], [2]).
4. At the end of your answer (only when you answered using the context), add a "Sources:" section listing the exact Source URL of each cited passage.
5. Keep your response concise, technical, and operationally useful for a SOC analyst."""


def format_context(retrieved_chunks: list[dict]) -> str:
    """Formatta i chunk recuperati in un contesto numerato leggibile dall'LLM."""
    blocks = []
    for idx, chunk in enumerate(retrieved_chunks, start=1):
        block = (
            f"[{idx}] Chunk ID: {chunk['chunk_id']} | Source URL: {chunk['source_url']}\n"
            f"{chunk['text']}\n"
            f"---"
        )
        blocks.append(block)
    return "\n".join(blocks)


def format_used_passages(
    answer: str,
    retrieved_chunks: list[dict],
    max_chars: int = 400,
) -> str:
    """Restituisce il testo dei passaggi citati nella risposta (o dei chunk recuperati se assenti)."""
    # Individua i riferimenti [1], [2], ... presenti nella risposta mantenendo l'ordine
    cited_indices: list[int] = []
    for match in re.findall(r"\[(\d+)\]", answer):
        idx = int(match)
        if 1 <= idx <= len(retrieved_chunks) and idx not in cited_indices:
            cited_indices.append(idx)

    if cited_indices:
        header = "Passaggi citati nella risposta:"
        selected_indices = cited_indices
    else:
        header = "Nessun passaggio citato (astensione) — passaggi verificati dal retriever:"
        selected_indices = list(range(1, len(retrieved_chunks) + 1))

    lines = [header]
    for idx in selected_indices:
        ch = retrieved_chunks[idx - 1]
        clean_text = " ".join(ch["text"].split())
        if len(clean_text) > max_chars:
            cut = clean_text.rfind(" ", 0, max_chars)
            excerpt = clean_text[: cut if cut > max_chars // 2 else max_chars] + "..."
        else:
            excerpt = clean_text

        lines.append(f"  [{idx}] {ch['chunk_id']} | Fonte: {ch['source_url']}")
        lines.append(f"      \"{excerpt}\"")

    return "\n".join(lines)


def retrieve_chunks(
    query: str,
    chunks: list[dict],
    bm25,
    embeddings,
    emb_model,
    mode: str = "hybrid",
    top_k: int = 5,
) -> list[dict]:
    """Seleziona il motore di ricerca richiesto e restituisce i top_k chunk."""
    if mode == "bm25":
        return search_bm25(query, chunks, bm25, top_k=top_k)
    if mode == "semantic":
        return search_semantic(query, chunks, embeddings, emb_model, top_k=top_k)
    if mode == "hybrid":
        return search_hybrid(query, chunks, bm25, embeddings, emb_model, top_k=top_k)
    raise ValueError(f"Modalità non valida: '{mode}'. Usa 'bm25', 'semantic' o 'hybrid'.")


def answer_question(
    query: str,
    chunks: list[dict],
    bm25,
    embeddings,
    emb_model,
    mode: str = "hybrid",
    top_k: int = 5,
    llm_model: str = DEFAULT_LLM_MODEL,
    stream: bool = False,
    pre_retrieved: list[dict] | None = None,
) -> dict:
    """Esegue retrieval + generazione RAG (con supporto streaming) e restituisce risposta e fonti."""
    # 1. Recupero dei chunk (riusa pre_retrieved se già mostrati all'utente dalla CLI)
    retrieved = (
        pre_retrieved
        if pre_retrieved is not None
        else retrieve_chunks(query, chunks, bm25, embeddings, emb_model, mode=mode, top_k=top_k)
    )

    # 2. Composizione del contesto numerato
    context_text = format_context(retrieved)
    user_message = (
        f"Context:\n{context_text}\n\n"
        f"Question: {query}"
    )

    # 3. Chiamata all'LLM locale via Ollama (interfaccia OpenAI-compatibile)
    client = OpenAI(base_url=OLLAMA_BASE_URL, api_key=OLLAMA_API_KEY)
    request_kwargs = {
        "model": llm_model,
        "temperature": 0.0,
        "max_tokens": DEFAULT_MAX_TOKENS,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
    }

    if stream:
        # Modalità streaming: stampa ogni parola appena generata da Ollama
        pieces = []
        stream_resp = client.chat.completions.create(stream=True, **request_kwargs)
        for event in stream_resp:
            delta = event.choices[0].delta.content if event.choices else None
            if delta:
                print(delta, end="", flush=True)
                pieces.append(delta)
        print()
        answer_text = "".join(pieces).strip()
    else:
        response = client.chat.completions.create(**request_kwargs)
        answer_text = (response.choices[0].message.content or "").strip()

    # 4. Struttura pulita con risposta e chunk recuperati
    retrieved_summary = [
        {
            "chunk_id": item["chunk_id"],
            "doc_name": item["doc_name"],
            "source_url": item["source_url"],
            "score": item["score"],
            "text": item["text"],
        }
        for item in retrieved
    ]

    return {
        "query": query,
        "mode": mode,
        "answer": answer_text,
        "retrieved_chunks": retrieved_summary,
    }


if __name__ == "__main__":
    chunks = load_chunks()
    bm25 = build_bm25_index(chunks)
    emb_model = load_embedding_model()
    embeddings = build_or_load_embeddings(chunks, emb_model)
    print()

    test_questions = [
        "What does Windows Event ID 4625 indicate?",
        "How do attackers use PowerShell (T1059.001) and how can defenders detect it?",
        "What is the CVE-2021-44228 Log4Shell vulnerability and how do I patch Apache Log4j?",
    ]

    for i, question in enumerate(test_questions, start=1):
        print(f"==================== DOMANDA {i} ====================")
        print(f"Query: {question}\n")

        result = answer_question(
            query=question,
            chunks=chunks,
            bm25=bm25,
            embeddings=embeddings,
            emb_model=emb_model,
            mode="hybrid",
            top_k=5,
            llm_model=DEFAULT_LLM_MODEL,
        )

        print("Chunk recuperati (mode=hybrid):")
        for rank, ch in enumerate(result["retrieved_chunks"], start=1):
            print(f"  [{rank}] {ch['chunk_id']} | score={ch['score']} | {ch['source_url']}")

        print("\nRisposta LLM (llama3.1:8b):")
        print(result["answer"])
        print("\n" + format_used_passages(result["answer"], result["retrieved_chunks"]))
        print("===================================================\n")
