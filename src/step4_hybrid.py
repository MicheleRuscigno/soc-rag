"""
Fase 3C - Ricerca ibrida tramite Reciprocal Rank Fusion (RRF).
Combina i risultati lessicali di BM25 e quelli semantici di Sentence Transformers
senza dover normalizzare scale di punteggio diverse, sommando 1 / (rrf_k + rank)
per ciascun motore in cui compare un chunk.
"""

try:
    from step2_bm25 import build_bm25_index, load_chunks, search_bm25
    from step3_semantic import (
        build_or_load_embeddings,
        load_embedding_model,
        search_semantic,
    )
except ImportError:
    from src.step2_bm25 import build_bm25_index, load_chunks, search_bm25
    from src.step3_semantic import (
        build_or_load_embeddings,
        load_embedding_model,
        search_semantic,
    )


def search_hybrid(
    query: str,
    chunks: list[dict],
    bm25,
    embeddings,
    model,
    top_k: int = 5,
    candidate_k: int = 20,
    rrf_k: int = 60,
) -> list[dict]:
    """Combina i top candidate_k risultati di BM25 e ricerca semantica tramite RRF."""
    bm25_results = search_bm25(query, chunks, bm25, top_k=candidate_k)
    semantic_results = search_semantic(query, chunks, embeddings, model, top_k=candidate_k)

    # Dizionario di accumulo indicizzato per chunk_id
    fused: dict[str, dict] = {}

    # 1. Aggiunge i contributi RRF dalla classifica BM25 (rank parte da 1)
    for rank, item in enumerate(bm25_results, start=1):
        cid = item["chunk_id"]
        fused[cid] = {
            "chunk_id": cid,
            "doc_name": item["doc_name"],
            "source_url": item["source_url"],
            "score": 1.0 / (rrf_k + rank),
            "bm25_rank": rank,
            "semantic_rank": None,
            "text": item["text"],
        }

    # 2. Somma i contributi RRF dalla classifica semantica (rank parte da 1)
    for rank, item in enumerate(semantic_results, start=1):
        cid = item["chunk_id"]
        rrf_contrib = 1.0 / (rrf_k + rank)

        if cid in fused:
            fused[cid]["score"] += rrf_contrib
            fused[cid]["semantic_rank"] = rank
        else:
            fused[cid] = {
                "chunk_id": cid,
                "doc_name": item["doc_name"],
                "source_url": item["source_url"],
                "score": rrf_contrib,
                "bm25_rank": None,
                "semantic_rank": rank,
                "text": item["text"],
            }

    # Ordina per punteggio RRF decrescente e arrotonda a 6 decimali
    ranked = sorted(fused.values(), key=lambda item: item["score"], reverse=True)[:top_k]
    for item in ranked:
        item["score"] = round(float(item["score"]), 6)

    return ranked


if __name__ == "__main__":
    chunks = load_chunks()
    bm25 = build_bm25_index(chunks)
    model = load_embedding_model()
    embeddings = build_or_load_embeddings(chunks, model)
    print()

    test_queries = [
        "What does Windows Event ID 4625 indicate?",
        "An attacker stole a user session cookie to bypass MFA, how do I respond?",
    ]

    for i, query in enumerate(test_queries, start=1):
        print(f"=== QUERY {i}: {query} ===")
        results = search_hybrid(query, chunks, bm25, embeddings, model, top_k=5)
        for rank, res in enumerate(results, start=1):
            preview = res["text"][:120].replace("\n", " ")
            print(
                f"{rank}. [{res['chunk_id']}] "
                f"(rrf={res['score']:.6f} | bm25_rank={res['bm25_rank']} | sem_rank={res['semantic_rank']}) "
                f"-> {preview}..."
            )
        print()
