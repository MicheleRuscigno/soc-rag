"""
Fase 5B - Valutazione completa del motore SOC-RAG.
Parte 1: confronta i 3 motori di retrieval (BM25, Semantico, Ibrido RRF) sulle 15 domande
         nel corpus (Recall@5, Hit@5, DocHit@5) suddivise tra Totale, Lexical e Semantic.
Parte 2: valuta la generazione end-to-end (mode='hybrid', Ollama llama3.1:8b) su tutte
         e 20 le domande (citazioni, fonti corrette e astensione fuori corpus).
Salva i risultati grezzi in data/eval_results.json e il report in data/eval_report.md.
"""

import json
import re
from pathlib import Path

try:
    from step2_bm25 import build_bm25_index, load_chunks, search_bm25
    from step3_semantic import (
        build_or_load_embeddings,
        load_embedding_model,
        search_semantic,
    )
    from step4_hybrid import search_hybrid
    from step5_rag import DEFAULT_LLM_MODEL, answer_question
except ImportError:
    from src.step2_bm25 import build_bm25_index, load_chunks, search_bm25
    from src.step3_semantic import (
        build_or_load_embeddings,
        load_embedding_model,
        search_semantic,
    )
    from src.step4_hybrid import search_hybrid
    from src.step5_rag import DEFAULT_LLM_MODEL, answer_question

# Percorsi file di input e output
BASE_DIR = Path(__file__).resolve().parent.parent
EVAL_QUESTIONS_FILE = BASE_DIR / "data" / "eval_questions.json"
EVAL_RESULTS_FILE = BASE_DIR / "data" / "eval_results.json"
EVAL_REPORT_FILE = BASE_DIR / "data" / "eval_report.md"

MODES = ("bm25", "semantic", "hybrid")
TOP_K = 5


def retrieve_by_mode(mode: str, query: str, chunks: list[dict], bm25, embeddings, emb_model, top_k: int = TOP_K) -> list[dict]:
    """Richiama il motore di ricerca corrispondente a `mode`."""
    if mode == "bm25":
        return search_bm25(query, chunks, bm25, top_k=top_k)
    if mode == "semantic":
        return search_semantic(query, chunks, embeddings, emb_model, top_k=top_k)
    if mode == "hybrid":
        return search_hybrid(query, chunks, bm25, embeddings, emb_model, top_k=top_k)
    raise ValueError(f"Modalità non supportata: {mode}")


def compute_retrieval_metrics(retrieved: list[dict], expected_ids: list[str], expected_doc: str) -> dict:
    """Calcola Recall@5, Hit@5 e DocHit@5 per una singola domanda e un singolo motore."""
    top_ids = [item["chunk_id"] for item in retrieved]
    top_docs = [item["doc_name"] for item in retrieved]

    matched_ids = set(top_ids) & set(expected_ids)
    recall_at_5 = len(matched_ids) / len(expected_ids) if expected_ids else 0.0
    hit_at_5 = 1 if matched_ids else 0
    doc_hit_at_5 = 1 if expected_doc in top_docs else 0

    return {
        "recall_at_5": round(recall_at_5, 4),
        "hit_at_5": hit_at_5,
        "doc_hit_at_5": doc_hit_at_5,
        "top_chunk_ids": top_ids,
        "top_docs": top_docs,
    }


def average_metrics(rows: list[dict], mode: str) -> dict:
    """Calcola le medie di Recall@5, Hit@5 e DocHit@5 su un sottoinsieme di domande."""
    if not rows:
        return {"count": 0, "recall_at_5": 0.0, "hit_at_5": 0.0, "doc_hit_at_5": 0.0}

    n = len(rows)
    return {
        "count": n,
        "recall_at_5": round(sum(r["metrics"][mode]["recall_at_5"] for r in rows) / n, 4),
        "hit_at_5": round(sum(r["metrics"][mode]["hit_at_5"] for r in rows) / n, 4),
        "doc_hit_at_5": round(sum(r["metrics"][mode]["doc_hit_at_5"] for r in rows) / n, 4),
    }


def evaluate_retrieval(questions: list[dict], chunks: list[dict], bm25, embeddings, emb_model) -> dict:
    """Esegue la Parte 1: confronto automatico di BM25, Semantico e Ibrido sulle domande in-corpus."""
    in_corpus_questions = [q for q in questions if q["in_corpus"]]
    per_question = []

    for q in in_corpus_questions:
        mode_metrics = {}
        for mode in MODES:
            retrieved = retrieve_by_mode(mode, q["question"], chunks, bm25, embeddings, emb_model, top_k=TOP_K)
            mode_metrics[mode] = compute_retrieval_metrics(
                retrieved=retrieved,
                expected_ids=q["expected_chunk_ids"],
                expected_doc=q["expected_doc"],
            )

        per_question.append(
            {
                "id": q["id"],
                "query_type": q["query_type"],
                "expected_doc": q["expected_doc"],
                "expected_chunk_ids": q["expected_chunk_ids"],
                "question": q["question"],
                "metrics": mode_metrics,
            }
        )

    lexical_rows = [r for r in per_question if r["query_type"] == "lexical"]
    semantic_rows = [r for r in per_question if r["query_type"] == "semantic"]

    summary = {
        "total": {m: average_metrics(per_question, m) for m in MODES},
        "lexical": {m: average_metrics(lexical_rows, m) for m in MODES},
        "semantic": {m: average_metrics(semantic_rows, m) for m in MODES},
    }

    return {"summary": summary, "per_question": per_question}


def check_abstained(answer: str) -> bool:
    """Restituisce True se la risposta dichiara correttamente che non può rispondere dal contesto."""
    lower = answer.lower()
    markers = ("cannot answer", "not contain", "no information")
    return any(marker in lower for marker in markers)


def evaluate_generation(
    questions: list[dict],
    chunks: list[dict],
    bm25,
    embeddings,
    emb_model,
    doc_url_map: dict[str, str],
) -> dict:
    """Esegue la Parte 2: generazione RAG in modalità 'hybrid' su tutte le 20 domande."""
    results = []
    total = len(questions)

    print("\n--- PARTE 2: VALUTAZIONE GENERAZIONE RAG (mode='hybrid') ---", flush=True)
    for idx, q in enumerate(questions, start=1):
        print(f"[{idx:02d}/{total}] {q['id']} ({q['query_type']})...", flush=True)

        rag_out = answer_question(
            query=q["question"],
            chunks=chunks,
            bm25=bm25,
            embeddings=embeddings,
            emb_model=emb_model,
            mode="hybrid",
            top_k=TOP_K,
            llm_model=DEFAULT_LLM_MODEL,
        )

        answer = rag_out["answer"]
        retrieved_chunks = rag_out["retrieved_chunks"]
        retrieved_ids = [c["chunk_id"] for c in retrieved_chunks]

        # Verifiche automatiche in base al tipo di domanda
        if not q["in_corpus"]:
            checks = {
                "abstained_correctly": check_abstained(answer),
            }
        else:
            expected_url = doc_url_map.get(q["expected_doc"], "")
            checks = {
                "has_citation_marker": bool(re.search(r"\[\d+\]", answer)),
                "cited_expected_doc": bool(expected_url and expected_url.lower() in answer.lower()),
                "retrieval_hit": bool(set(retrieved_ids) & set(q["expected_chunk_ids"])),
            }

        results.append(
            {
                "id": q["id"],
                "query_type": q["query_type"],
                "in_corpus": q["in_corpus"],
                "question": q["question"],
                "expected_doc": q["expected_doc"],
                "expected_chunk_ids": q["expected_chunk_ids"],
                "expected_answer": q["expected_answer"],
                "generated_answer": answer,
                "retrieved_chunks": retrieved_chunks,
                "checks": checks,
            }
        )

    # Statistiche riassuntive della generazione
    in_rows = [r for r in results if r["in_corpus"]]
    ooc_rows = [r for r in results if not r["in_corpus"]]

    summary = {
        "in_corpus_count": len(in_rows),
        "out_of_corpus_count": len(ooc_rows),
        "has_citation_marker_count": sum(1 for r in in_rows if r["checks"]["has_citation_marker"]),
        "cited_expected_doc_count": sum(1 for r in in_rows if r["checks"]["cited_expected_doc"]),
        "retrieval_hit_count": sum(1 for r in in_rows if r["checks"]["retrieval_hit"]),
        "abstained_correctly_count": sum(1 for r in ooc_rows if r["checks"]["abstained_correctly"]),
    }

    return {"summary": summary, "per_question": results}


def print_retrieval_tables(retrieval_eval: dict) -> None:
    """Stampa a schermo le tabelle riassuntive e il dettaglio Q01..Q15 del retrieval."""
    summary = retrieval_eval["summary"]

    print("\n================ PARTE 1: VALUTAZIONE RETRIEVAL (top_k=5) ================")
    for group_key, group_label in [
        ("total", "TOTALE (15 domande in-corpus)"),
        ("lexical", "SOLO LEXICAL (7 domande)"),
        ("semantic", "SOLO SEMANTIC (8 domande)"),
    ]:
        print(f"\n--- {group_label} ---")
        print(f"{'Motore':<12} | {'Recall@5':>10} | {'Hit@5':>10} | {'DocHit@5':>10}")
        print("-" * 52)
        for mode in MODES:
            m = summary[group_key][mode]
            print(
                f"{mode:<12} | {m['recall_at_5']:>10.4f} | {m['hit_at_5']:>10.4f} | {m['doc_hit_at_5']:>10.4f}"
            )

    print("\n--- DETTAGLIO PER DOMANDA (Q01..Q15) ---")
    print(f"{'ID':<4} | {'Tipo':<8} | {'BM25 (R/H/D)':<16} | {'SEM (R/H/D)':<16} | {'HYB (R/H/D)':<16} | Documento atteso")
    print("-" * 105)
    for row in retrieval_eval["per_question"]:
        def fmt(mode: str) -> str:
            m = row["metrics"][mode]
            return f"{m['recall_at_5']:.2f} / {m['hit_at_5']} / {m['doc_hit_at_5']}"

        print(
            f"{row['id']:<4} | {row['query_type']:<8} | "
            f"{fmt('bm25'):<16} | {fmt('semantic'):<16} | {fmt('hybrid'):<16} | {row['expected_doc']}"
        )


def print_generation_summary(generation_eval: dict) -> None:
    """Stampa a schermo il riepilogo delle verifiche sulla generazione RAG."""
    s = generation_eval["summary"]
    n_in = s["in_corpus_count"]
    n_ooc = s["out_of_corpus_count"]

    print("\n================ PARTE 2: RIEPILOGO GENERAZIONE RAG (hybrid) ================")
    print(f"In-corpus ({n_in} domande):")
    print(f"  - retrieval_hit:       {s['retrieval_hit_count']}/{n_in} ({s['retrieval_hit_count'] / n_in:.1%})")
    print(f"  - has_citation_marker: {s['has_citation_marker_count']}/{n_in} ({s['has_citation_marker_count'] / n_in:.1%})")
    print(f"  - cited_expected_doc:  {s['cited_expected_doc_count']}/{n_in} ({s['cited_expected_doc_count'] / n_in:.1%})")
    print(f"Out-of-corpus ({n_ooc} domande):")
    print(f"  - abstained_correctly: {s['abstained_correctly_count']}/{n_ooc} ({s['abstained_correctly_count'] / n_ooc:.1%})")

    print("\n--- DETTAGLIO VERIFICHE GENERAZIONE (Q01..Q20) ---")
    for row in generation_eval["per_question"]:
        flags = ", ".join(f"{k}={v}" for k, v in row["checks"].items())
        print(f"  {row['id']} ({row['query_type']:<13}): {flags}")


def build_markdown_report(retrieval_eval: dict, generation_eval: dict) -> str:
    """Costruisce un report Markdown pulito e leggibile da salvare in data/eval_report.md."""
    lines = [
        "# SOC-RAG — Report di Valutazione",
        "",
        f"- **Modello LLM:** `{DEFAULT_LLM_MODEL}` (Ollama locale, `temperature=0.0`)",
        f"- **Top-K retrieval:** `{TOP_K}`",
        "- **Benchmark:** 20 domande (`7 lexical`, `8 semantic`, `5 out_of_corpus`)",
        "",
        "## Parte 1 — Valutazione del Retrieval (15 domande in-corpus)",
        "",
    ]

    summary = retrieval_eval["summary"]
    for group_key, group_title in [
        ("total", "Medie complessive (15 domande)"),
        ("lexical", "Solo domande Lexical (7 domande)"),
        ("semantic", "Solo domande Semantic (8 domande)"),
    ]:
        lines.append(f"### {group_title}")
        lines.append("")
        lines.append("| Motore | Recall@5 | Hit@5 | DocHit@5 |")
        lines.append("| :--- | ---: | ---: | ---: |")
        for mode in MODES:
            m = summary[group_key][mode]
            lines.append(
                f"| `{mode}` | {m['recall_at_5']:.4f} | {m['hit_at_5']:.4f} | {m['doc_hit_at_5']:.4f} |"
            )
        lines.append("")

    lines.extend(
        [
            "### Dettaglio per domanda (Q01–Q15)",
            "",
            "| ID | Tipo | Documento atteso | BM25 (R@5 / Hit / Doc) | Semantic (R@5 / Hit / Doc) | Hybrid (R@5 / Hit / Doc) |",
            "| :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
    )
    for row in retrieval_eval["per_question"]:
        def fmt_md(mode: str) -> str:
            m = row["metrics"][mode]
            return f"{m['recall_at_5']:.2f} / {m['hit_at_5']} / {m['doc_hit_at_5']}"

        lines.append(
            f"| `{row['id']}` | `{row['query_type']}` | `{row['expected_doc']}` | "
            f"{fmt_md('bm25')} | {fmt_md('semantic')} | {fmt_md('hybrid')} |"
        )

    s = generation_eval["summary"]
    n_in = s["in_corpus_count"]
    n_ooc = s["out_of_corpus_count"]

    lines.extend(
        [
            "",
            "## Parte 2 — Valutazione della Generazione RAG (`mode='hybrid'`)",
            "",
            "| Metrica | Risultato | Percentuale |",
            "| :--- | ---: | ---: |",
            f"| `retrieval_hit` (in-corpus) | {s['retrieval_hit_count']}/{n_in} | {s['retrieval_hit_count'] / n_in:.1%} |",
            f"| `has_citation_marker` (in-corpus) | {s['has_citation_marker_count']}/{n_in} | {s['has_citation_marker_count'] / n_in:.1%} |",
            f"| `cited_expected_doc` (in-corpus) | {s['cited_expected_doc_count']}/{n_in} | {s['cited_expected_doc_count'] / n_in:.1%} |",
            f"| `abstained_correctly` (out-of-corpus) | {s['abstained_correctly_count']}/{n_ooc} | {s['abstained_correctly_count'] / n_ooc:.1%} |",
            "",
            "### Dettaglio completo delle 20 domande",
            "",
        ]
    )

    for row in generation_eval["per_question"]:
        lines.append(f"#### {row['id']} — `{row['query_type']}`")
        lines.append("")
        lines.append(f"**Domanda:** {row['question']}")
        lines.append("")
        if row["expected_doc"]:
            expected_cids = ", ".join(f"`{c}`" for c in row["expected_chunk_ids"])
            lines.append(f"**Atteso:** `{row['expected_doc']}` ({expected_cids})")
        else:
            lines.append("**Atteso:** Fuori corpus (astensione)")
        lines.append("")
        lines.append("**Chunk recuperati (`hybrid`, top 5):**")
        for rank, ch in enumerate(row["retrieved_chunks"], start=1):
            lines.append(f"- `[{rank}]` `{ch['chunk_id']}` (score={ch['score']}) — {ch['source_url']}")
        lines.append("")
        lines.append(f"**Risposta attesa:** {row['expected_answer']}")
        lines.append("")
        lines.append("**Risposta generata (`llama3.1:8b`):**")
        lines.append("")
        lines.append("```text")
        lines.append(row["generated_answer"])
        lines.append("```")
        lines.append("")
        flags_str = " | ".join(f"`{k}={v}`" for k, v in row["checks"].items())
        lines.append(f"**Flag di verifica:** {flags_str}")
        lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def main() -> None:
    """Esegue entrambe le parti della valutazione e salva JSON e report Markdown."""
    chunks = load_chunks()
    questions = json.loads(EVAL_QUESTIONS_FILE.read_text(encoding="utf-8"))

    # Mappa doc_name -> source_url per verificare la citazione della fonte attesa
    doc_url_map = {c["doc_name"]: c["source_url"] for c in chunks}

    # Costruzione degli indici
    bm25 = build_bm25_index(chunks)
    emb_model = load_embedding_model()
    embeddings = build_or_load_embeddings(chunks, emb_model)

    # Parte 1: valutazione automatica retrieval
    retrieval_eval = evaluate_retrieval(questions, chunks, bm25, embeddings, emb_model)
    print_retrieval_tables(retrieval_eval)

    # Parte 2: valutazione generazione end-to-end su tutte e 20 le domande
    generation_eval = evaluate_generation(questions, chunks, bm25, embeddings, emb_model, doc_url_map)
    print_generation_summary(generation_eval)

    # Salvataggio risultati grezzi in JSON
    full_results = {
        "config": {
            "llm_model": DEFAULT_LLM_MODEL,
            "top_k": TOP_K,
            "num_chunks": len(chunks),
            "num_questions": len(questions),
        },
        "retrieval": retrieval_eval,
        "generation": generation_eval,
    }
    EVAL_RESULTS_FILE.write_text(
        json.dumps(full_results, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    # Salvataggio report leggibile in Markdown
    report_md = build_markdown_report(retrieval_eval, generation_eval)
    EVAL_REPORT_FILE.write_text(report_md, encoding="utf-8")

    print(f"\nRisultati salvati in: {EVAL_RESULTS_FILE}")
    print(f"Report salvato in:    {EVAL_REPORT_FILE}")


if __name__ == "__main__":
    main()
