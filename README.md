🇮🇹 [Leggi questo README in Italiano](README.it.md)

# SOC-RAG — A Local RAG Engine Built from Scratch for SOC Analysts

## The Problem in Plain English

When a security alert goes off inside a company, the analyst on duty has to figure out what happened and how to stop it in just a few minutes. The answers exist, but they are spread across long technical manuals, Windows log guides, and incident response playbooks. Turning to a generic cloud chatbot is rarely an option in a Security Operations Center (SOC): you cannot paste internal incident details into external servers for privacy reasons, and a model answering purely from memory can easily invent a plausible-sounding command or code that is completely wrong.

**SOC-RAG** solves this by running entirely on your own computer and working like an "open-book" assistant. Instead of guessing from memory, it first searches a local collection of official security manuals to find the exact paragraphs relevant to the analyst's question, then asks a local language model to write an answer using only those passages. Every answer shows the supporting passage and its original link so the analyst can verify it immediately — and if the manuals do not contain the answer, the assistant explicitly refuses to guess.

---

## Project Overview

**SOC-RAG** is a university project (Project A8 + Hybrid Search extension) implementing a complete **Retrieval-Augmented Generation (RAG)** pipeline in plain Python, without high-level RAG frameworks such as LangChain or LlamaIndex.

The system indexes **15 official cybersecurity documents** (**423 chunks** total) across three complementary categories:
- **5 MITRE ATT&CK techniques:** `T1059.001` (PowerShell), `T1110` (Brute Force), `T1003.001` (LSASS Memory), `T1566.001` (Spearphishing Attachment), `T1078` (Valid Accounts).
- **5 Windows Security Event IDs** (Microsoft Learn): `4625` (Failed Logon), `4688` (Process Creation), `4720` (User Created), `4672` (Special Privileges), `1102` (Audit Log Cleared).
- **5 Microsoft Zero Trust SOC Playbooks:** Phishing, Password Spray, Token Theft, Illicit App Consent, Compromised/Malicious App.

The engine compares three retrieval strategies (**lexical BM25**, **dense semantic search** with Sentence Transformers, and **hybrid search via Reciprocal Rank Fusion**) and generates grounded, cited answers through a local LLM served by **Ollama** over its OpenAI-compatible API (`http://localhost:11434/v1`).

---

## Repository Structure

```text
soc-rag/
├── src/
│   ├── step0_download_docs.py   # Downloads and extracts the 15 official pages into clean Markdown (requests + trafilatura)
│   ├── step1_chunking.py        # Splits documents into chunks (max 900 chars, 150 overlap) saved in data/chunks.json
│   ├── step2_bm25.py            # Lexical retriever (BM25Okapi) with a custom tokenizer regex for SOC codes
│   ├── step3_semantic.py        # Semantic retriever (all-MiniLM-L6-v2, L2-normalized) with disk cache embeddings.npy
│   ├── step4_hybrid.py          # Hybrid retriever combining BM25 + Semantic via Reciprocal Rank Fusion (RRF, k=60)
│   ├── step5_rag.py             # Numbered context builder, anti-hallucination prompt, Ollama call & used-passage printer
│   ├── step6_evaluate.py        # Automated evaluation of retrieval (Q01–Q15) and RAG generation (Q01–Q20)
│   └── ask.py                   # Interactive CLI for live demos (llama3.2:3b, top_k=3, streaming + used passages & URLs)
├── data/
│   ├── docs/                    # 15 official Markdown documents with SOURCE_URL on line 1
│   ├── chunks.json              # 423 chunks produced by step1_chunking.py
│   ├── embeddings.npy           # Cached L2-normalized embeddings matrix (423 x 384, ~650 KB)
│   ├── eval_questions.json      # 20-question benchmark (7 lexical, 8 semantic, 5 out_of_corpus)
│   ├── eval_results.json        # Raw evaluation metrics and outputs in JSON
│   └── eval_report.md           # Full Markdown report with tables, separate manual audit & all 20 generated answers
├── docs/
│   ├── relazione_soc_rag.pdf    # Short technical report (4 A4 pages)
│   └── presentazione_soc_rag.pdf # Official presentation slides (11 widescreen slides)
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git exclusions (.venv, __pycache__, temporary/private files)
├── README.md                    # English documentation (this file)
└── README.it.md                 # Italian documentation
```

---

## Prerequisites

- **Python 3.10+** (tested on Python 3.12)
- **Ollama** installed and running locally (`http://localhost:11434`) with both models pulled:

```bash
ollama pull llama3.1:8b   # used for official benchmark evaluation (step5_rag.py / step6_evaluate.py)
ollama pull llama3.2:3b   # lightweight model (~2.6 GB RAM, faster on CPU) used by default in the live CLI (ask.py)
```

*(Make sure the Ollama service is running before executing `step5_rag.py`, `step6_evaluate.py`, or `ask.py`.)*

---

## Installation and Reproduction

### Windows (PowerShell)

```powershell
# 1. Create and activate the virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Re-run the full pipeline step by step (optional: pre-built data/ artifacts are already included)
python src/step0_download_docs.py
python src/step1_chunking.py
python src/step2_bm25.py
python src/step3_semantic.py
python src/step4_hybrid.py
python src/step5_rag.py

# 4. Run the complete evaluation (regenerates data/eval_results.json and data/eval_report.md)
python src/step6_evaluate.py

# 5. Start the interactive live CLI (streaming answer + used passages and source URLs)
python src/ask.py
```

*(If you prefer **`uv`**, you can set up the environment with `uv venv .venv` followed by `uv pip install -r requirements.txt`.)*

### macOS / Linux

```bash
# 1. Create and activate the virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Re-run the pipeline, evaluation, and interactive CLI
python src/step0_download_docs.py
python src/step1_chunking.py
python src/step4_hybrid.py
python src/step6_evaluate.py
python src/ask.py
```

Inside `src/ask.py`, you can switch retrieval mode, model, or `top_k` live without restarting using `mode <bm25|semantic|hybrid>`, `model <name>` (e.g. `model llama3.1:8b`), `topk <1..10>`, or `exit`.

---

## Evaluation Summary

Evaluation was executed via `src/step6_evaluate.py` on the 20-question English benchmark (`data/eval_questions.json`) with `top_k = 5` and `llama3.1:8b` (`temperature = 0.0`). Full per-question outputs are available in [`data/eval_report.md`](data/eval_report.md).

### Retrieval (15 in-corpus questions)

| Subset | Retriever | Recall@5 | Hit@5 | DocHit@5 |
| :--- | :--- | ---: | ---: | ---: |
| **Total (15 questions)** | `bm25` | **0.7333** | **0.8667** | **0.9333** |
| **Total (15 questions)** | `semantic` | 0.6000 | 0.7333 | 0.8667 |
| **Total (15 questions)** | `hybrid` (RRF) | **0.7333** | **0.8667** | **0.9333** |
| **Lexical only (7 questions)** | `bm25` | **1.0000** | **1.0000** | **1.0000** |
| **Lexical only (7 questions)** | `semantic` | 0.6429 | 0.7143 | 0.7143 |
| **Lexical only (7 questions)** | `hybrid` (RRF) | **1.0000** | **1.0000** | **1.0000** |
| **Semantic only (8 questions)** | `bm25` | 0.5000 | 0.7500 | 0.8750 |
| **Semantic only (8 questions)** | `semantic` | **0.5625** | 0.7500 | **1.0000** |
| **Semantic only (8 questions)** | `hybrid` (RRF) | 0.5000 | 0.7500 | 0.8750 |

### RAG Generation (`mode='hybrid'`, 20 questions)

| Automated Metric | Result | Percentage |
| :--- | ---: | ---: |
| `retrieval_hit` (in-corpus, 15 questions) | **13/15** | **86.7%** |
| `has_citation_marker` (`[1]`, `[2]`, ...) | **15/15** | **100.0%** |
| `cited_expected_doc` (expected URL cited) | **12/15** | **80.0%** |
| `abstained_correctly` (out-of-corpus, 5 questions) | **5/5** | **100.0%** |

### Separate Manual Audit (Answer Correctness vs Citation Relevance)

| Dimension (15 in-corpus questions) | Correct / Relevant | Partial | Wrong / Irrelevant / Contaminated |
| :--- | :--- | :--- | :--- |
| **Answer correctness** | **9/15 (60.0%)** (`Q01–Q07`, `Q11`, `Q14`) | **3/15 (20.0%)** (`Q09`, `Q13`, `Q15`) | **3/15 (20.0%)** (`Q08`, `Q10`, `Q12`) |
| **Cited passage relevance** | **9/15 (60.0%)** (`Q01–Q07`, `Q11`, `Q14`) | **2/15 (13.3%)** (`Q09`, `Q15`) | **4/15 (26.7%)** (`Q08`, `Q10`, `Q12`, `Q13`) |

Key findings from the manual inspection include **5/5 (100%)** clean abstention on out-of-corpus queries (notably `Q17` on Linux `/var/log/auth.log` despite 5 retrieved `mitre_T1110` chunks mentioning `sshd`), **Context Contamination** on `Q08` hidden behind all-green automated flags, **RRF false consensus** and citation mismatch on `Q13` (useful partial steps citing `playbook_password_spray` instead of `playbook_token_theft`), and retrieval-error propagation without abstention on `Q10` and `Q12`.

---

## Author & Course

- **Author:** Michele Ruscigno — Matricola `199235`
- **Course:** Intelligenza Artificiale Applicata — Prof. Fabio Pellacini
