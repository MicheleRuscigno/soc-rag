"""
Fase 3B - Motore di ricerca semantico con Sentence Transformers.
Calcola (e mette in cache su data/embeddings.npy) gli embedding normalizzati
dei chunk SOC con all-MiniLM-L6-v2 e cerca i chunk più simili via prodotto scalare
(equivalente alla similarità coseno su vettori normalizzati).
"""

from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer

try:
    from step2_bm25 import load_chunks
except ImportError:
    from src.step2_bm25 import load_chunks

# Percorsi principali e modello predefinito
BASE_DIR = Path(__file__).resolve().parent.parent
EMBEDDINGS_FILE = BASE_DIR / "data" / "embeddings.npy"
DEFAULT_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def load_embedding_model(model_name: str = DEFAULT_MODEL_NAME) -> SentenceTransformer:
    """Carica il modello SentenceTransformer dalla cache locale (fallback online se assente)."""
    try:
        # Evita chiamate di rete verso Hugging Face a ogni avvio (più rapido e funziona offline)
        return SentenceTransformer(model_name, local_files_only=True)
    except Exception:
        return SentenceTransformer(model_name)


def build_or_load_embeddings(
    chunks: list[dict],
    model: SentenceTransformer,
    cache_path: Path = EMBEDDINGS_FILE,
) -> np.ndarray:
    """Carica gli embedding da cache se coerenti con chunks, altrimenti li calcola e salva."""
    cache_path = Path(cache_path)

    if cache_path.exists():
        cached = np.load(cache_path)
        if cached.shape[0] == len(chunks):
            print(f"Embedding caricati dalla cache: {cache_path} {cached.shape}")
            return cached

    print(f"Calcolo embedding per {len(chunks)} chunk...")
    texts = [chunk["text"] for chunk in chunks]
    # normalize_embeddings=True rende il prodotto scalare equivalente alla similarità coseno
    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=False,
    )

    cache_path.parent.mkdir(parents=True, exist_ok=True)
    np.save(cache_path, embeddings)
    print(f"Embedding salvati in cache: {cache_path} {embeddings.shape}")
    return embeddings


def search_semantic(
    query: str,
    chunks: list[dict],
    embeddings: np.ndarray,
    model: SentenceTransformer,
    top_k: int = 5,
) -> list[dict]:
    """Cerca i top_k chunk più simili semanticamente alla query usando similarità coseno."""
    query_emb = model.encode(
        query,
        normalize_embeddings=True,
        convert_to_numpy=True,
    )

    # Prodotto scalare tra matrice (N, D) e vettore (D,) -> vettore di N similarità coseno
    scores = embeddings @ query_emb

    # Prende gli indici dei top_k punteggi più alti in ordine decrescente
    top_indices = np.argsort(scores)[::-1][:top_k]

    results = []
    for idx in top_indices:
        chunk = chunks[int(idx)]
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
    model = load_embedding_model()
    embeddings = build_or_load_embeddings(chunks, model)
    print()

    test_queries = [
        "What does Windows Event ID 4625 indicate?",
        "An attacker stole a user session cookie to bypass MFA, how do I respond?",
    ]

    for i, query in enumerate(test_queries, start=1):
        print(f"=== QUERY {i}: {query} ===")
        results = search_semantic(query, chunks, embeddings, model, top_k=5)
        for rank, res in enumerate(results, start=1):
            preview = res["text"][:120].replace("\n", " ")
            print(f"{rank}. [{res['chunk_id']}] (score={res['score']:.4f}) -> {preview}...")
        print()
