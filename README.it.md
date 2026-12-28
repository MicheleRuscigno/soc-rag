🇬🇧 [Read this README in English](README.md)

# SOC-RAG — Motore RAG Locale da Zero per Analisti SOC

## Il problema in parole semplici

Quando in un'azienda scatta un allarme di sicurezza informatica, l'analista di turno ha pochi minuti per capire cosa sta succedendo e come bloccare l'intrusione. Le informazioni giuste esistono, ma sono sparse in manuali tecnici molto lunghi, guide agli eventi di Windows e procedure ufficiali di emergenza. Affidarsi a una chat AI generica nel cloud di solito non è possibile in un Security Operations Center (SOC): per motivi di privacy non si possono inviare dettagli su incidenti interni a server esterni, e un modello che risponde "a memoria" può facilmente inventare un codice o un comando plausibile ma sbagliato.

**SOC-RAG** affronta questo problema girando interamente sul proprio computer e lavorando "a libro aperto". Prima di rispondere, il sistema cerca dentro una raccolta locale di manuali ufficiali i pochi paragrafi che riguardano davvero la domanda dell'analista, e solo dopo chiede a un modello linguistico locale di scrivere la risposta usando esclusivamente quei testi. Ogni risposta mostra sempre il passaggio usato e il link originale per una verifica immediata — e se l'informazione non c'è nei manuali, l'assistente si rifiuta di inventare.

---

## Panoramica del progetto

**SOC-RAG** è un progetto universitario (Progetto A8 + estensione Ricerca Ibrida) che implementa da zero — senza framework RAG ad alto livello come LangChain o LlamaIndex — una pipeline completa di **Retrieval-Augmented Generation (RAG)** in Python puro.

Il sistema indicizza **15 documenti ufficiali di cybersecurity** (**423 chunk** totali) suddivisi in tre categorie complementari:
- **5 tecniche MITRE ATT&CK:** `T1059.001` (PowerShell), `T1110` (Brute Force), `T1003.001` (LSASS Memory), `T1566.001` (Spearphishing Attachment), `T1078` (Valid Accounts).
- **5 Windows Security Event ID** (Microsoft Learn): `4625` (Failed Logon), `4688` (Process Creation), `4720` (User Created), `4672` (Special Privileges), `1102` (Audit Log Cleared).
- **5 Microsoft Zero Trust SOC Playbook:** Phishing, Password Spray, Token Theft, Illicit App Consent, Compromised/Malicious App.

Il motore confronta tre strategie di recupero (**BM25 lessicale**, **ricerca semantica** con Sentence Transformers e **ricerca ibrida tramite Reciprocal Rank Fusion**) e genera risposte citate con un LLM locale servito da **Ollama** tramite endpoint OpenAI-compatibile (`http://localhost:11434/v1`).

---

## Struttura del repository

```text
soc-rag/
├── src/
│   ├── step0_download_docs.py   # Scarica ed estrae le 15 pagine ufficiali in Markdown pulito (requests + trafilatura)
│   ├── step1_chunking.py        # Divide i documenti in chunk (max 900 car., overlap 150) salvati in data/chunks.json
│   ├── step2_bm25.py            # Motore lessicale (BM25Okapi) con regex pensata per i codici tecnici SOC
│   ├── step3_semantic.py        # Motore semantico (all-MiniLM-L6-v2, normalizzato L2) con cache embeddings.npy
│   ├── step4_hybrid.py          # Fusione ibrida BM25 + Semantico tramite Reciprocal Rank Fusion (RRF, k=60)
│   ├── step5_rag.py             # Contesto numerato, prompt anti-allucinazione, chiamata Ollama e stampa passaggi usati
│   ├── step6_evaluate.py        # Valutazione automatica del retrieval (Q01–Q15) e della generazione RAG (Q01–Q20)
│   └── ask.py                   # CLI interattiva per demo dal vivo (llama3.2:3b, top_k=3, streaming + passaggi e URL)
├── data/
│   ├── docs/                    # 15 documenti ufficiali in Markdown con SOURCE_URL sulla prima riga
│   ├── chunks.json              # 423 chunk generati da step1_chunking.py
│   ├── embeddings.npy           # Cache della matrice di embedding normalizzati (423 x 384, ~650 KB)
│   ├── eval_questions.json      # Benchmark di 20 domande (7 lexical, 8 semantic, 5 out_of_corpus)
│   ├── eval_results.json        # Metriche e risultati grezzi completi in JSON
│   └── eval_report.md           # Report completo in Markdown con tabelle, audit manuale separato e 20 risposte
├── docs/
│   ├── relazione_soc_rag.pdf    # Relazione tecnica breve (4 pagine A4)
│   └── presentazione_soc_rag.pdf # Slide ufficiali (11 slide orizzontali)
├── requirements.txt             # Dipendenze Python
├── .gitignore                   # Esclusioni Git (.venv, __pycache__, file temporanei/privati)
├── README.md                    # Documentazione in inglese
└── README.it.md                 # Documentazione in italiano (questo file)
```

---

## Prerequisiti

- **Python 3.10+** (testato su Python 3.12)
- **Ollama** installato e attivo in locale (`http://localhost:11434`) con entrambi i modelli scaricati:

```bash
ollama pull llama3.1:8b   # usato nella valutazione ufficiale (step5_rag.py / step6_evaluate.py)
ollama pull llama3.2:3b   # modello leggero (~2,6 GB RAM, più rapido su CPU) usato di default nella demo live (ask.py)
```

*(Assicurati che il servizio Ollama sia attivo prima di eseguire `step5_rag.py`, `step6_evaluate.py` o `ask.py`.)*

---

## Installazione ed esecuzione da zero

### Windows (PowerShell)

```powershell
# 1. Crea e attiva l'ambiente virtuale
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Installa le dipendenze
pip install -r requirements.txt

# 3. Riesegui la pipeline passo-passo (opzionale: i file in data/ sono già presenti)
python src/step0_download_docs.py
python src/step1_chunking.py
python src/step2_bm25.py
python src/step3_semantic.py
python src/step4_hybrid.py
python src/step5_rag.py

# 4. Esegui la valutazione completa (rigenera data/eval_results.json e data/eval_report.md)
python src/step6_evaluate.py

# 5. Avvia la CLI interattiva per la demo dal vivo (risposta in streaming + passaggi usati e URL)
python src/ask.py
```

*(In alternativa, con **`uv`** puoi creare l'ambiente e installare le dipendenze con `uv venv .venv` seguito da `uv pip install -r requirements.txt`.)*

### macOS / Linux

```bash
# 1. Crea e attiva l'ambiente virtuale
python3 -m venv .venv
source .venv/bin/activate

# 2. Installa le dipendenze
pip install -r requirements.txt

# 3. Riesegui pipeline, valutazione e CLI interattiva
python src/step0_download_docs.py
python src/step1_chunking.py
python src/step4_hybrid.py
python src/step6_evaluate.py
python src/ask.py
```

Dentro `src/ask.py` è possibile cambiare al volo modalità, modello o numero di chunk senza riavviare usando i comandi `mode <bm25|semantic|hybrid>`, `model <nome>` (es. `model llama3.1:8b`), `topk <1..10>`, oppure `exit`.

---

## Riepilogo dei risultati di valutazione

Valutazione eseguita con `src/step6_evaluate.py` sul benchmark di 20 domande in inglese (`data/eval_questions.json`), con `top_k = 5` e `llama3.1:8b` (`temperature = 0.0`). Il dettaglio completo domanda per domanda è disponibile in [`data/eval_report.md`](data/eval_report.md).

### Retrieval (15 domande in-corpus)

| Sottoinsieme | Motore | Recall@5 | Hit@5 | DocHit@5 |
| :--- | :--- | ---: | ---: | ---: |
| **Totale (15 domande)** | `bm25` | **0.7333** | **0.8667** | **0.9333** |
| **Totale (15 domande)** | `semantic` | 0.6000 | 0.7333 | 0.8667 |
| **Totale (15 domande)** | `hybrid` (RRF) | **0.7333** | **0.8667** | **0.9333** |
| **Solo Lexical (7 domande)** | `bm25` | **1.0000** | **1.0000** | **1.0000** |
| **Solo Lexical (7 domande)** | `semantic` | 0.6429 | 0.7143 | 0.7143 |
| **Solo Lexical (7 domande)** | `hybrid` (RRF) | **1.0000** | **1.0000** | **1.0000** |
| **Solo Semantic (8 domande)** | `bm25` | 0.5000 | 0.7500 | 0.8750 |
| **Solo Semantic (8 domande)** | `semantic` | **0.5625** | 0.7500 | **1.0000** |
| **Solo Semantic (8 domande)** | `hybrid` (RRF) | 0.5000 | 0.7500 | 0.8750 |

### Generazione RAG (`mode='hybrid'`, 20 domande)

| Metrica automatica | Risultato | Percentuale |
| :--- | ---: | ---: |
| `retrieval_hit` (in-corpus, 15 domande) | **13/15** | **86.7%** |
| `has_citation_marker` (citazioni `[1]`, `[2]`, ...) | **15/15** | **100.0%** |
| `cited_expected_doc` (URL atteso nella risposta) | **12/15** | **80.0%** |
| `abstained_correctly` (astensione fuori corpus, 5 domande) | **5/5** | **100.0%** |

### Audit manuale separato (Correttezza della risposta vs Pertinenza del passaggio citato)

| Dimensione (15 domande in-corpus) | Corretta / Pertinente | Parziale | Errata / Non pertinente / Contaminata |
| :--- | :--- | :--- | :--- |
| **Correttezza della risposta** | **9/15 (60.0%)** (`Q01–Q07`, `Q11`, `Q14`) | **3/15 (20.0%)** (`Q09`, `Q13`, `Q15`) | **3/15 (20.0%)** (`Q08`, `Q10`, `Q12`) |
| **Pertinenza del passaggio citato** | **9/15 (60.0%)** (`Q01–Q07`, `Q11`, `Q14`) | **2/15 (13.3%)** (`Q09`, `Q15`) | **4/15 (26.7%)** (`Q08`, `Q10`, `Q12`, `Q13`) |

Dall'ispezione manuale emergono **5/5 (100%)** astensioni corrette sulle domande fuori corpus (in particolare `Q17` su Linux `/var/log/auth.log` nonostante 5 chunk di `mitre_T1110` che citano `sshd`), un caso di **Context Contamination** su `Q08` nascosto dietro 3 flag automatici verdi, un caso di **falso consenso RRF** con citazione non pertinente su `Q13` (passi parzialmente utili ma citando `playbook_password_spray` invece di `playbook_token_theft`) e la propagazione dell'errore di retrieval senza astensione su `Q10` e `Q12`.

---

## Autore e Corso

- **Autore:** Michele Ruscigno — Matricola `199235`
- **Corso:** Intelligenza Artificiale Applicata — Prof. Fabio Pellacini
