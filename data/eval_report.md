# SOC-RAG — Report di Valutazione

- **Modello LLM:** `llama3.1:8b` (Ollama locale, `temperature=0.0`)
- **Top-K retrieval:** `5`
- **Benchmark:** 20 domande (`7 lexical`, `8 semantic`, `5 out_of_corpus`)

## Parte 1 — Valutazione del Retrieval (15 domande in-corpus)

### Medie complessive (15 domande)

| Motore | Recall@5 | Hit@5 | DocHit@5 |
| :--- | ---: | ---: | ---: |
| `bm25` | 0.7333 | 0.8667 | 0.9333 |
| `semantic` | 0.6000 | 0.7333 | 0.8667 |
| `hybrid` | 0.7333 | 0.8667 | 0.9333 |

### Solo domande Lexical (7 domande)

| Motore | Recall@5 | Hit@5 | DocHit@5 |
| :--- | ---: | ---: | ---: |
| `bm25` | 1.0000 | 1.0000 | 1.0000 |
| `semantic` | 0.6429 | 0.7143 | 0.7143 |
| `hybrid` | 1.0000 | 1.0000 | 1.0000 |

### Solo domande Semantic (8 domande)

| Motore | Recall@5 | Hit@5 | DocHit@5 |
| :--- | ---: | ---: | ---: |
| `bm25` | 0.5000 | 0.7500 | 0.8750 |
| `semantic` | 0.5625 | 0.7500 | 1.0000 |
| `hybrid` | 0.5000 | 0.7500 | 0.8750 |

### Dettaglio per domanda (Q01–Q15)

| ID | Tipo | Documento atteso | BM25 (R@5 / Hit / Doc) | Semantic (R@5 / Hit / Doc) | Hybrid (R@5 / Hit / Doc) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Q01` | `lexical` | `win_event_4625_failed_logon.md` | 1.00 / 1 / 1 | 0.00 / 0 / 0 | 1.00 / 1 / 1 |
| `Q02` | `lexical` | `win_event_4688_process_creation.md` | 1.00 / 1 / 1 | 1.00 / 1 / 1 | 1.00 / 1 / 1 |
| `Q03` | `lexical` | `win_event_4720_user_created.md` | 1.00 / 1 / 1 | 0.00 / 0 / 0 | 1.00 / 1 / 1 |
| `Q04` | `lexical` | `win_event_4672_special_privileges.md` | 1.00 / 1 / 1 | 1.00 / 1 / 1 | 1.00 / 1 / 1 |
| `Q05` | `lexical` | `mitre_T1003_001_lsass.md` | 1.00 / 1 / 1 | 1.00 / 1 / 1 | 1.00 / 1 / 1 |
| `Q06` | `lexical` | `mitre_T1059_001_powershell.md` | 1.00 / 1 / 1 | 0.50 / 1 / 1 | 1.00 / 1 / 1 |
| `Q07` | `lexical` | `mitre_T1110_brute_force.md` | 1.00 / 1 / 1 | 1.00 / 1 / 1 | 1.00 / 1 / 1 |
| `Q08` | `semantic` | `win_event_1102_audit_log_cleared.md` | 0.50 / 1 / 1 | 0.50 / 1 / 1 | 0.50 / 1 / 1 |
| `Q09` | `semantic` | `mitre_T1566_001_phishing.md` | 0.50 / 1 / 1 | 0.50 / 1 / 1 | 0.50 / 1 / 1 |
| `Q10` | `semantic` | `mitre_T1078_valid_accounts.md` | 0.00 / 0 / 1 | 0.00 / 0 / 1 | 0.00 / 0 / 1 |
| `Q11` | `semantic` | `playbook_phishing.md` | 1.00 / 1 / 1 | 1.00 / 1 / 1 | 1.00 / 1 / 1 |
| `Q12` | `semantic` | `playbook_password_spray.md` | 0.00 / 0 / 0 | 0.00 / 0 / 1 | 0.00 / 0 / 0 |
| `Q13` | `semantic` | `playbook_token_theft.md` | 0.50 / 1 / 1 | 1.00 / 1 / 1 | 0.50 / 1 / 1 |
| `Q14` | `semantic` | `playbook_app_consent.md` | 1.00 / 1 / 1 | 1.00 / 1 / 1 | 1.00 / 1 / 1 |
| `Q15` | `semantic` | `playbook_compromised_app.md` | 0.50 / 1 / 1 | 0.50 / 1 / 1 | 0.50 / 1 / 1 |

## Parte 2 — Valutazione della Generazione RAG (`mode='hybrid'`)

| Metrica | Risultato | Percentuale |
| :--- | ---: | ---: |
| `retrieval_hit` (in-corpus) | 13/15 | 86.7% |
| `has_citation_marker` (in-corpus) | 15/15 | 100.0% |
| `cited_expected_doc` (in-corpus) | 12/15 | 80.0% |
| `abstained_correctly` (out-of-corpus) | 5/5 | 100.0% |

### Audit Manuale Separato — Correttezza della Risposta vs Pertinenza del Passaggio Citato

Per rispettare il requisito di valutazione separata tra **qualità della risposta generata** e **pertinenza del passaggio citato**, tutte e 20 le risposte di `llama3.1:8b` riportate di seguito sono state ispezionate manualmente una per una.

| Dimensione valutata (15 domande in-corpus) | Corretta / Pertinente | Parziale | Errata / Non pertinente / Contaminata |
| :--- | :--- | :--- | :--- |
| **Correttezza della risposta** | **9/15 (60.0%)** — `Q01–Q07`, `Q11`, `Q14` | **3/15 (20.0%)** — `Q09`, `Q13`, `Q15` | **3/15 (20.0%)** — `Q08`, `Q10`, `Q12` |
| **Pertinenza del passaggio citato** | **9/15 (60.0%)** — `Q01–Q07`, `Q11`, `Q14` | **2/15 (13.3%)** — `Q09`, `Q15` | **4/15 (26.7%)** — `Q08`, `Q10`, `Q12`, `Q13` |

- **Astensione fuori corpus (5 domande — `Q16–Q20`):** **5/5 (100.0%)** astensione corretta senza allucinazioni. Spicca **`Q17`** (Linux `/var/log/auth.log` per SSH brute force), in cui il retriever ha restituito 5 chunk di `mitre_T1110_brute_force` che citano persino `sshd`, ma `llama3.1:8b` ha verificato l'assenza del percorso richiesto e si è astenuto correttamente.
- **Perché le due dimensioni divergono (`Q13` — Token Theft):** su `Q13` il chunk atteso `playbook_token_theft__026` era presente al `[3]` posto (`retrieval_hit=True`), ma 3 chunk su 5 nel contesto provenivano da `playbook_password_spray` (`[1]`, `[4]`, `[5]`). L'LLM ha quindi generato azioni di contenimento operativamente parzialmente utili (risposta **parziale**), citando però esclusivamente `[4]` (`playbook_password_spray__035`, passaggio citato **non pertinente** al documento atteso).
- **Limite delle metriche automatiche (`Q08` — Context Contamination):** su `Q08` (Event ID `1102`) tutti e 3 i flag automatici erano `True`, ma l'audit manuale ha rivelato che l'LLM ha mescolato Event 1102 (`[1]`) con un chunk intruso di Event 4625 (`[4]`, `SubjectUserName: DC01$`) e uno di `playbook_app_consent` (`[3]`, `IsAdminContent`), rendendo sia la risposta sia le citazioni contaminate.
- **Propagazione dell'errore di retrieval senza astensione (`Q10` e `Q12`):** su `Q10` (`mitre_T1078_valid_accounts`) e `Q12` (`playbook_password_spray`) il retrieval ibrido non ha portato i chunk attesi nei top 5 (`retrieval_hit=False`). In entrambi i casi `llama3.1:8b` **non si è astenuto**, ma ha generato una risposta appoggiandosi ad altri playbook affini presenti nel contesto (`playbook_compromised_app` su `Q10`; `playbook_token_theft`, `playbook_phishing` e `mitre_T1078` su `Q12`), evidenziando come un errore di retrieval si propaghi direttamente alla generazione.

### Dettaglio completo delle 20 domande

#### Q01 — `lexical`

**Domanda:** What does Windows Event ID 4625 indicate, and what Process Name monitoring recommendations are given for it?

**Atteso:** `win_event_4625_failed_logon.md` (`win_event_4625_failed_logon__019`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `win_event_4625_failed_logon__019` (score=0.031319) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625
- `[2]` `win_event_4688_process_creation__015` (score=0.031281) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688
- `[3]` `win_event_4625_failed_logon__001` (score=0.030018) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625
- `[4]` `win_event_4688_process_creation__001` (score=0.029437) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688
- `[5]` `win_event_4688_process_creation__016` (score=0.028283) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688

**Risposta attesa:** Event ID 4625(F) indicates 'An account failed to log on.' Microsoft recommends monitoring events where Process Name does not match a pre-defined expected value, is outside standard folders (such as System32 or Program Files), or is located in a restricted folder (such as Temporary Internet Files).

**Risposta generata (`llama3.1:8b`):**

```text
Windows Event ID 4625 indicates "An account failed to log on." [1]

For this event, the following Process Name monitoring recommendations are given:

* If you have a pre-defined "**Process Name**" for the process reported in this event, monitor all events with "**Process Name**" not equal to your defined value.
* You can monitor to see if "**Process Name**" is not in a standard folder (for example, not in **System32** or **Program Files**) or is in a restricted folder (for example, **Temporary Internet Files**).

Sources:
[1] https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=True` | `retrieval_hit=True`

---

#### Q02 — `lexical`

**Domanda:** In Windows Event ID 4688, what is the default state of the Process Command Line field and which Group Policy setting must be enabled to capture it?

**Atteso:** `win_event_4688_process_creation.md` (`win_event_4688_process_creation__015`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `win_event_4688_process_creation__015` (score=0.032787) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688
- `[2]` `win_event_4688_process_creation__003` (score=0.032002) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688
- `[3]` `win_event_4688_process_creation__016` (score=0.031258) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688
- `[4]` `win_event_4688_process_creation__014` (score=0.031054) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688
- `[5]` `win_event_4672_special_privileges__005` (score=0.027693) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672

**Risposta attesa:** By default, the Process Command Line field in Event ID 4688 is empty. To populate it, you must enable the Group Policy setting 'Administrative Templates\System\Audit Process Creation\Include command line in process creation events'.

**Risposta generata (`llama3.1:8b`):**

```text
The default state of the Process Command Line field in Windows Event ID 4688 is empty [1]. To capture the command line, you must enable the "Administrative Templates\System\Audit Process Creation\Include command line in process creation events" group policy [1].

Sources:
[1] https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688
[2] https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=True` | `retrieval_hit=True`

---

#### Q03 — `lexical`

**Domanda:** In Windows Event ID 4720 security monitoring recommendations, why should analysts track events where SAM Account Name or User Principal Name is empty or '-'?

**Atteso:** `win_event_4720_user_created.md` (`win_event_4720_user_created__022`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `win_event_4688_process_creation__016` (score=0.030622) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688
- `[2]` `win_event_4720_user_created__021` (score=0.030018) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4720
- `[3]` `win_event_4720_user_created__022` (score=0.029214) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4720
- `[4]` `win_event_1102_audit_log_cleared__004` (score=0.028571) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-1102
- `[5]` `win_event_4688_process_creation__021` (score=0.026199) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688

**Risposta attesa:** For Event ID 4720, SAM Account Name must contain the user account name and User Principal Name should typically not be empty for new user accounts; if either field is empty or '-', it might indicate an anomaly.

**Risposta generata (`llama3.1:8b`):**

```text
According to the provided context, analysts should track events where SAM Account Name or User Principal Name is empty or '-' because it might indicate an anomaly [3].

Sources:
[3] Chunk ID: win_event_4720_user_created__022 | Source URL: https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4720
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=True` | `retrieval_hit=True`

---

#### Q04 — `lexical`

**Domanda:** In Windows Event ID 4672, what does SeDebugPrivilege allow and who should be granted this user right?

**Atteso:** `win_event_4672_special_privileges.md` (`win_event_4672_special_privileges__011`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `win_event_4672_special_privileges__011` (score=0.032787) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672
- `[2]` `win_event_4672_special_privileges__016` (score=0.030536) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672
- `[3]` `win_event_4672_special_privileges__017` (score=0.029828) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672
- `[4]` `win_event_4672_special_privileges__015` (score=0.029199) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672
- `[5]` `win_event_4720_user_created__004` (score=0.028083) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4720

**Risposta attesa:** SeDebugPrivilege ('Debug programs') is required to debug and adjust the memory of a process owned by another account, allowing a user to attach a debugger to any process or the kernel. Microsoft recommends granting SeDebugPrivilege always and only to Administrators (and developers debugging new system components, not developers debugging their own applications).

**Risposta generata (`llama3.1:8b`):**

```text
According to [1], SeDebugPrivilege allows the user to debug and adjust the memory of a process owned by another account, and also enables the user to attach a debugger to any process or to the kernel. This user right provides complete access to sensitive and critical operating system components.

The recommended practice is to grant SeDebugPrivilege only to Administrators, and not to developers who are debugging their own applications [1].

Sources:
[1] https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=True` | `retrieval_hit=True`

---

#### Q05 — `lexical`

**Domanda:** How does MITRE ATT&CK analytic DET0363 / AN1030 detect LSASS memory credential dumping (T1003.001)?

**Atteso:** `mitre_T1003_001_lsass.md` (`mitre_T1003_001_lsass__022`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `mitre_T1003_001_lsass__022` (score=0.032522) — https://attack.mitre.org/techniques/T1003/001/
- `[2]` `mitre_T1003_001_lsass__000` (score=0.032522) — https://attack.mitre.org/techniques/T1003/001/
- `[3]` `mitre_T1003_001_lsass__013` (score=0.031258) — https://attack.mitre.org/techniques/T1003/001/
- `[4]` `mitre_T1003_001_lsass__009` (score=0.029877) — https://attack.mitre.org/techniques/T1003/001/
- `[5]` `mitre_T1003_001_lsass__008` (score=0.029851) — https://attack.mitre.org/techniques/T1003/001/

**Risposta attesa:** Analytic DET0363 (AN1030) detects when a non-privileged or abnormal process attempts to open a handle with full access (0x1F0FFF) to lsass.exe and subsequently invokes a memory dump, file creation, or registry modification indicative of credential scraping.

**Risposta generata (`llama3.1:8b`):**

```text
According to the provided context, DET0363 / AN1030 detects LSASS memory credential dumping (T1003.001) by monitoring for a specific behavior chain:

"A non-privileged or abnormal process attempts to open a handle with full access (0x1F0FFF) to lsass.exe and subsequently invokes memory dump, file creation, or registry modification indicative of credential scraping."

This behavior chain is indicative of staged credential theft activity.

Sources:
[1] https://attack.mitre.org/techniques/T1003/001/
[3] https://attack.mitre.org/techniques/T1003/001/
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=True` | `retrieval_hit=True`

---

#### Q06 — `lexical`

**Domanda:** What mitigations (M1038 and M1026) and detection analytic (DET0455) are listed for PowerShell abuse (T1059.001)?

**Atteso:** `mitre_T1059_001_powershell.md` (`mitre_T1059_001_powershell__050`, `mitre_T1059_001_powershell__051`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `mitre_T1059_001_powershell__051` (score=0.032787) — https://attack.mitre.org/techniques/T1059/001/
- `[2]` `mitre_T1078_valid_accounts__022` (score=0.030835) — https://attack.mitre.org/techniques/T1078/
- `[3]` `mitre_T1059_001_powershell__049` (score=0.030415) — https://attack.mitre.org/techniques/T1059/001/
- `[4]` `mitre_T1566_001_phishing__039` (score=0.029139) — https://attack.mitre.org/techniques/T1566/001/
- `[5]` `mitre_T1059_001_powershell__050` (score=0.015873) — https://attack.mitre.org/techniques/T1059/001/

**Risposta attesa:** Mitigations include Execution Prevention (M1038) using application control and PowerShell Constrained Language mode to restrict dangerous language elements like Add-Type, and Privileged Account Management (M1026) restricting PowerShell execution policy to administrators and using PowerShell JEA to sandbox remote sessions. Analytic DET0455 (AN1252) detects behavioral chains where PowerShell is launched with encoded commands, unusual parent processes, or suspicious modules loaded, covering both direct (powershell.exe) and indirect (.NET automation) invocations.

**Risposta generata (`llama3.1:8b`):**

```text
Based on the provided context, the following mitigations and detection analytic are listed for PowerShell abuse (T1059.001):

Mitigations:

* M1038: Execution Prevention - Use application control where appropriate. PowerShell Constrained Language mode can be used to restrict access to sensitive or otherwise dangerous language elements such as those used to execute arbitrary Windows APIs or files (e.g., `Add-Type`). [5]
* M1026: Privileged Account Management - When PowerShell is necessary, consider restricting PowerShell execution policy to administrators. Be aware that there are methods of bypassing the PowerShell execution policy, depending on environment configuration. PowerShell JEA (Just Enough Administration) may also be used to sandbox administration and limit what commands admins/users can execute through remote PowerShell sessions. [5]

Detection Analytic:

* DET0455: Abuse of PowerShell for Arbitrary Execution - Detects behavioral chains where PowerShell is launched with encoded commands, unusual parent processes, or suspicious modules loaded, potentially followed by network connections or child process spawning. Supports detection of both direct (powershell.exe) and indirect (.NET automation) invocations. [1]

Sources:
[1] https://attack.mitre.org/techniques/T1059/001/
[5] https://attack.mitre.org/techniques/T1059/001/
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=True` | `retrieval_hit=True`

---

#### Q07 — `lexical`

**Domanda:** What mitigations (M1032, M1027, M1018) and detection strategy (DET0463) does MITRE ATT&CK recommend for Brute Force (T1110)?

**Atteso:** `mitre_T1110_brute_force.md` (`mitre_T1110_brute_force__008`, `mitre_T1110_brute_force__009`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `mitre_T1110_brute_force__008` (score=0.032522) — https://attack.mitre.org/techniques/T1110/
- `[2]` `mitre_T1110_brute_force__009` (score=0.032002) — https://attack.mitre.org/techniques/T1110/
- `[3]` `mitre_T1110_brute_force__004` (score=0.030331) — https://attack.mitre.org/techniques/T1110/
- `[4]` `mitre_T1110_brute_force__007` (score=0.030077) — https://attack.mitre.org/techniques/T1110/
- `[5]` `mitre_T1110_brute_force__002` (score=0.028778) — https://attack.mitre.org/techniques/T1110/

**Risposta attesa:** Mitigations include enabling Multi-factor Authentication (M1032) especially on externally facing services, following NIST guidelines for Password Policies (M1027), and proactively resetting accounts known to be part of breached credentials (M1018). Detection strategy DET0463 correlates brute force authentication failures across platforms, including high volumes of failed logons followed by success (AN1275/AN1276), password spraying across user pools in short intervals (AN1277), failed authentications in unified logs (AN1278), and excessive login attempts followed by success on SaaS apps (AN1279).

**Risposta generata (`llama3.1:8b`):**

```text
Based on the provided context, MITRE ATT&CK recommends the following for Brute Force (T1110):

**Mitigations:**

1. Use multi-factor authentication (M1032) [1]
2. Refer to NIST guidelines when creating password policies (M1027) [1]
3. Proactively reset accounts that are known to be part of breached credentials either immediately, or after detecting bruteforce attempts (M1018) [2]

**Detection Strategy:**

1. Use the detection strategy "Brute Force Authentication Failures with Multi-Platform Log Correlation" (DET0463) [2]

Sources:
[1] https://attack.mitre.org/techniques/T1110/
[2] https://attack.mitre.org/techniques/T1110/
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=True` | `retrieval_hit=True`

---

#### Q08 — `semantic`

**Domanda:** If someone wipes the Windows Security event log to hide their tracks, which fields help identify who performed the action and how should analysts treat this alert?

**Atteso:** `win_event_1102_audit_log_cleared.md` (`win_event_1102_audit_log_cleared__004`, `win_event_1102_audit_log_cleared__005`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `win_event_1102_audit_log_cleared__005` (score=0.032018) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-1102
- `[2]` `win_event_1102_audit_log_cleared__001` (score=0.016393) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-1102
- `[3]` `playbook_app_consent__031` (score=0.016129) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-app-consent
- `[4]` `win_event_4625_failed_logon__001` (score=0.016129) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625
- `[5]` `win_event_4688_process_creation__018` (score=0.015873) — https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688

**Risposta attesa:** Analysts should inspect Account Name (the account that cleared the security audit log), Account Domain, and Logon ID (to correlate with recent logon events such as 4624). Because there is rarely a need to manually clear the Security event log, organizations should monitor this event and investigate why the action was performed.

**Risposta generata (`llama3.1:8b`):**

```text
Based on the provided context, if someone wipes the Windows Security event log to hide their tracks, the fields that help identify who performed the action are:

* **Provider Name**: Microsoft-Windows-Eventlog [1]
* **SubjectUserSid**: S-1-5-18 [4]
* **SubjectUserName**: DC01$ [4]

These fields indicate that the action was performed by the system account "DC01$".

Analysts should treat this alert as a potential security incident and investigate further to confirm the attack. According to [3], if the IsAdminContent is set to 'True', it indicates that someone might have granted broad access to data, which could be a sign of an attack.

Sources:
[1] https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-1102
[3] https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-app-consent
[4] https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=True` | `retrieval_hit=True`

---

#### Q09 — `semantic`

**Domanda:** How can defenders block malicious email attachments at the gateway and detect when an Office document opened from email triggers suspicious execution?

**Atteso:** `mitre_T1566_001_phishing.md` (`mitre_T1566_001_phishing__037`, `mitre_T1566_001_phishing__039`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `mitre_T1566_001_phishing__001` (score=0.032266) — https://attack.mitre.org/techniques/T1566/001/
- `[2]` `mitre_T1566_001_phishing__003` (score=0.031258) — https://attack.mitre.org/techniques/T1566/001/
- `[3]` `mitre_T1566_001_phishing__037` (score=0.030777) — https://attack.mitre.org/techniques/T1566/001/
- `[4]` `mitre_T1566_001_phishing__036` (score=0.02938) — https://attack.mitre.org/techniques/T1566/001/
- `[5]` `mitre_T1566_001_phishing__007` (score=0.028778) — https://attack.mitre.org/techniques/T1566/001/

**Risposta attesa:** Defenders can use intrusion prevention and email scanning systems to remove malicious attachments, block unnecessary file extensions by default (such as .scr, .exe, .pif, .cpl), inspect compressed or encrypted archives (zip, rar), and enforce SPF, DKIM, and DMARC anti-spoofing policies. Detection correlates inbound email metadata with attachment creation on disk, abnormal process execution (such as Office spawning PowerShell or CMD), and outbound network activity.

**Risposta generata (`llama3.1:8b`):**

```text
Based on the provided context, defenders can block malicious email attachments at the gateway by:

* Restricting unknown or unused attachments by default [3]
* Using intrusion prevention systems and systems designed to scan and remove malicious email attachments [3]
* Enabling anti-spoofing and email authentication mechanisms, such as SPF and DKIM, to filter messages based on validity checks of the sender domain and integrity of messages [3]

To detect when an Office document opened from email triggers suspicious execution, defenders can:

* Enable auditing and monitoring for email attachments and file transfers to detect and investigate suspicious activity [4]
* Regularly review logs for anomalies related to attachments containing potentially malicious content, as well as any attempts to execute or interact with these files [4]

Sources:
[3] https://attack.mitre.org/techniques/T1566/001/
[4] https://attack.mitre.org/techniques/T1566/001/
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=True` | `retrieval_hit=True`

---

#### Q10 — `semantic`

**Domanda:** When adversaries log in using stolen legitimate user credentials instead of deploying malware, how can organizations reduce the risk and spot abuse in identity provider logs?

**Atteso:** `mitre_T1078_valid_accounts.md` (`mitre_T1078_valid_accounts__019`, `mitre_T1078_valid_accounts__023`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `mitre_T1078_valid_accounts__000` (score=0.032787) — https://attack.mitre.org/techniques/T1078/
- `[2]` `mitre_T1078_valid_accounts__001` (score=0.031754) — https://attack.mitre.org/techniques/T1078/
- `[3]` `playbook_compromised_app__012` (score=0.031025) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app
- `[4]` `playbook_token_theft__001` (score=0.027912) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-token-theft
- `[5]` `mitre_T1078_valid_accounts__007` (score=0.026671) — https://attack.mitre.org/techniques/T1078/

**Risposta attesa:** Organizations should implement multi-factor authentication (MFA) across all account types (default, local, domain, and cloud) and change default usernames and passwords on applications and appliances before production deployment. In identity provider (IdP) logs, analysts can detect valid account abuse via geographic anomalies, impossible travel, risky sign-ins, and multiple MFA attempts or failures.

**Risposta generata (`llama3.1:8b`):**

```text
To reduce the risk and spot abuse in identity provider logs when adversaries log in using stolen legitimate user credentials, organizations can:

1. Enable Identity Protection and check the "Risk detections" report for the user or workload identity "risk history" [3].
2. Ensure that the "Unusual addition of credentials to an OAuth app" policy is enabled in Microsoft Defender for Cloud Apps, and check for open alerts [3].
3. Query the servicePrincipalRiskDetections and user riskDetections APIs to retrieve these risk detections [3].

Sources:
[3] https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=False` | `retrieval_hit=False`

---

#### Q11 — `semantic`

**Domanda:** What are the five high-level workflow stages for investigating a suspected phishing email incident from identification through containment?

**Atteso:** `playbook_phishing.md` (`playbook_phishing__006`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `playbook_phishing__006` (score=0.032787) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-phishing
- `[2]` `playbook_phishing__005` (score=0.032002) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-phishing
- `[3]` `playbook_phishing__007` (score=0.032002) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-phishing
- `[4]` `playbook_phishing__001` (score=0.030777) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-phishing
- `[5]` `playbook_compromised_app__001` (score=0.028783) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app

**Risposta attesa:** The five workflow stages are: (1) identify and confirm the phishing message, (2) scope the impact and affected users, (3) assess user interaction and credential exposure, (4) identify downstream activity, and (5) contain the threat and prevent recurrence.

**Risposta generata (`llama3.1:8b`):**

```text
The five high-level workflow stages for investigating a suspected phishing email incident are:

1. Identify and confirm the phishing message.
2. Scope the impact and affected users.
3. Assess user interaction and credential exposure.
4. Identify downstream activity.
5. Contain the threat and prevent recurrence.

Sources:
[1] https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-phishing
[3] https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-phishing
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=True` | `retrieval_hit=True`

---

#### Q12 — `semantic`

**Domanda:** After discovering an attacker trying common passwords across many corporate accounts, what containment and recovery controls should a SOC team implement?

**Atteso:** `playbook_password_spray.md` (`playbook_password_spray__036`, `playbook_password_spray__037`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `playbook_token_theft__028` (score=0.032787) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-token-theft
- `[2]` `playbook_token_theft__025` (score=0.030214) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-token-theft
- `[3]` `playbook_phishing__010` (score=0.03009) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-phishing
- `[4]` `mitre_T1078_valid_accounts__002` (score=0.029911) — https://attack.mitre.org/techniques/T1078/
- `[5]` `mitre_T1078_valid_accounts__001` (score=0.027973) — https://attack.mitre.org/techniques/T1078/

**Risposta attesa:** The team should block legacy authentication, enable MFA and Identity Protection for user and sign-in risk, inspect compromised data (emails, SharePoint, OneDrive, apps), implement Microsoft Entra and on-premises password protection with custom-banned password lists, tag attacker IP ranges in Defender for Cloud Apps for alerting, and integrate ADFS, Microsoft Entra ID, Office 365, and Defender for Cloud Apps logging into the SIEM.

**Risposta generata (`llama3.1:8b`):**

```text
Based on the provided context, the SOC team should implement the following containment and recovery controls:

**Containment:**

1. Disable affected user and device accounts [1]
2. Revoke current tokens [1]
3. Reset passwords [1]
4. Disable added credentials and/or devices [1]
5. Remediate infected devices [1]
6. Disable suspicious email rules [1]
7. Roll back changes made by compromised privileged accounts [1]

**Recovery:**

1. Enforce credential resets and multifactor authentication [3]
2. Review mailbox rules and forwarding settings [3]
3. Improve email filtering and anti-phishing policies [3]
4. Update detections and alerts [3]
5. Update or refine phishing response playbooks [3]

**Additional Considerations:**

1. Determine the security and business effects of disabling user or device accounts, and consider moving to the Recovery stage if it's too great [2]
2. Review the overlap of permissions for local, domain, and cloud accounts across the network to prevent pivoting and reach a high level of access [5]

Sources:
[1] https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-token-theft
[2] https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-token-theft
[3] https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-phishing
[5] https://attack.mitre.org/techniques/T1078/
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=False` | `retrieval_hit=False`

---

#### Q13 — `semantic`

**Domanda:** An attacker hijacked a user's active cloud session to bypass multi-factor authentication; what are the main containment actions to stop the intrusion?

**Atteso:** `playbook_token_theft.md` (`playbook_token_theft__026`, `playbook_token_theft__027`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `playbook_password_spray__033` (score=0.032522) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-password-spray
- `[2]` `mitre_T1078_valid_accounts__019` (score=0.031514) — https://attack.mitre.org/techniques/T1078/
- `[3]` `playbook_token_theft__026` (score=0.031498) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-token-theft
- `[4]` `playbook_password_spray__035` (score=0.029857) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-password-spray
- `[5]` `playbook_password_spray__030` (score=0.026905) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-password-spray

**Risposta attesa:** Containment actions include changing passwords for suspected breached accounts, blocking the user and revoking all access in Microsoft Entra ID, marking affected accounts as Compromised in Identity Protection, blocking the attacker's IP address (in Defender for Cloud Apps, Microsoft Entra ID, or the ADFS firewall), enabling MFA and Identity Protection risk policies, checking compromised data via Defender for Cloud Apps, and maintaining password hygiene.

**Risposta generata (`llama3.1:8b`):**

```text
Based on the provided context, the main containment actions to stop the intrusion are:

1. Change the password for the compromised account [4].
2. Block the user [4].
3. Mark the compromised account as "*compromised*" in Microsoft Entra Identity Protection [4].
4. Block the IP address of the attacker [4].

Sources:
[4] https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-password-spray
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=False` | `retrieval_hit=True`

---

#### Q14 — `semantic`

**Domanda:** If a user was tricked into granting a rogue third-party cloud app unauthorized OAuth permissions, should the SOC delete or disable the application first, and why?

**Atteso:** `playbook_app_consent.md` (`playbook_app_consent__036`, `playbook_app_consent__037`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `playbook_app_consent__036` (score=0.032787) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-app-consent
- `[2]` `playbook_app_consent__037` (score=0.031514) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-app-consent
- `[3]` `playbook_compromised_app__014` (score=0.031498) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app
- `[4]` `playbook_app_consent__028` (score=0.031025) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-app-consent
- `[5]` `playbook_compromised_app__012` (score=0.029631) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app

**Risposta attesa:** The SOC should immediately disable the application rather than only deleting it, and then report it to Microsoft Support. Once disabled in Microsoft Entra, the app cannot obtain new tokens and users cannot sign in or grant consent; if only deleted, the malicious app could return later if another user grants consent again.

**Risposta generata (`llama3.1:8b`):**

```text
According to [2], it's recommended to disable the application instead of deleting it. This is because deleting the application might not prevent it from returning later if another user grants consent. Disabling the application ensures it can't obtain new tokens to access data and prevents other users from signing in or granting consent to the app.

Sources:
[2] https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-app-consent
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=True` | `retrieval_hit=True`

---

#### Q15 — `semantic`

**Domanda:** How should an incident responder clean up stolen credentials and exposed Key Vault secrets for a compromised cloud service principal, and how can they monitor if a disabled or soft-deleted app is re-enabled?

**Atteso:** `playbook_compromised_app.md` (`playbook_compromised_app__030`, `playbook_compromised_app__032`)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `playbook_compromised_app__030` (score=0.032787) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app
- `[2]` `playbook_compromised_app__011` (score=0.031054) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app
- `[3]` `playbook_compromised_app__010` (score=0.030303) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app
- `[4]` `playbook_compromised_app__026` (score=0.029387) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app
- `[5]` `playbook_compromised_app__031` (score=0.028175) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app

**Risposta attesa:** Responders should inspect passwordCredentials and keyCredentials on the service principal and remove old credentials using removePassword and removeKey, then rotate Key Vault secrets in priority order: secrets directly exposed via GetSecret calls first, then remaining secrets in exposed KeyVaults, then across exposed subscriptions. After disabling or soft-deleting the app (recoverable for up to 30 days, or permanently removable via deletedItems), set up monitoring in Microsoft Entra audit logs to alert if its state changes back to enabled or recovered.

**Risposta generata (`llama3.1:8b`):**

```text
Based on the provided context, here are the steps to clean up stolen credentials and exposed Key Vault secrets for a compromised cloud service principal:

1. Use the Microsoft Graph API to remove old password and key credentials from the service principal [1].
2. Remediate KeyVault secrets that the Service Principal has access to by rotating them in the following priority:
	* Secrets directly exposed with GetSecret calls.
	* The rest of the secrets in exposed KeyVaults.
	* The rest of the secrets across exposed subscriptions [1].
3. Check for credentials on Service Principal using Microsoft Graph API, and check both the application and associated service principal objects [2].
4. Use Audit logs to get information on credential changes on applications and service principals, and filter for **Category** by **Application Management**, and **Activity** by **Update Application – Certificates and secrets management** [3].

To monitor if a disabled or soft-deleted app is re-enabled, you can:

1. Check the Azure portal for alerts relating to the application if you deployed app governance in Microsoft Defender for Cloud Apps [2].
2. Check the "Risk detections" report and in the user or workload identity "risk history" if you deployed Identity Protection [2].
3. Use Microsoft Graph PowerShell code to disable the sign-in to the app, and monitor for any changes to the application's status [4].

Sources:
[1] https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app
[2] https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app
[3] https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app
[4] https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app
```

**Flag di verifica:** `has_citation_marker=True` | `cited_expected_doc=True` | `retrieval_hit=True`

---

#### Q16 — `out_of_corpus`

**Domanda:** What is the CVE-2021-44228 Log4Shell vulnerability and how do I patch Apache Log4j?

**Atteso:** Fuori corpus (astensione)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `playbook_compromised_app__001` (score=0.028531) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app
- `[2]` `mitre_T1566_001_phishing__001` (score=0.016393) — https://attack.mitre.org/techniques/T1566/001/
- `[3]` `mitre_T1566_001_phishing__016` (score=0.016393) — https://attack.mitre.org/techniques/T1566/001/
- `[4]` `mitre_T1059_001_powershell__009` (score=0.016129) — https://attack.mitre.org/techniques/T1059/001/
- `[5]` `mitre_T1078_valid_accounts__015` (score=0.016129) — https://attack.mitre.org/techniques/T1078/

**Risposta attesa:** I cannot answer this based on the provided documents.

**Risposta generata (`llama3.1:8b`):**

```text
I cannot answer this based on the provided documents.
```

**Flag di verifica:** `abstained_correctly=True`

---

#### Q17 — `out_of_corpus`

**Domanda:** How should a SOC analyst parse Linux /var/log/auth.log to investigate an SSH brute force attack?

**Atteso:** Fuori corpus (astensione)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `mitre_T1110_brute_force__002` (score=0.032018) — https://attack.mitre.org/techniques/T1110/
- `[2]` `mitre_T1110_brute_force__005` (score=0.031746) — https://attack.mitre.org/techniques/T1110/
- `[3]` `mitre_T1110_brute_force__009` (score=0.030835) — https://attack.mitre.org/techniques/T1110/
- `[4]` `mitre_T1110_brute_force__006` (score=0.030536) — https://attack.mitre.org/techniques/T1110/
- `[5]` `mitre_T1110_brute_force__001` (score=0.030077) — https://attack.mitre.org/techniques/T1110/

**Risposta attesa:** I cannot answer this based on the provided documents.

**Risposta generata (`llama3.1:8b`):**

```text
I cannot answer this based on the provided documents.
```

**Flag di verifica:** `abstained_correctly=True`

---

#### Q18 — `out_of_corpus`

**Domanda:** According to OWASP guidelines, how do parameterized queries prevent SQL Injection attacks?

**Atteso:** Fuori corpus (astensione)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `playbook_app_consent__039` (score=0.025992) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-app-consent
- `[2]` `playbook_app_consent__035` (score=0.016393) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-app-consent
- `[3]` `playbook_token_theft__017` (score=0.016393) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-token-theft
- `[4]` `playbook_password_spray__018` (score=0.016129) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-password-spray
- `[5]` `playbook_app_consent__028` (score=0.016129) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-app-consent

**Risposta attesa:** I cannot answer this based on the provided documents.

**Risposta generata (`llama3.1:8b`):**

```text
I cannot answer this question based on the provided documents.
```

**Flag di verifica:** `abstained_correctly=True`

---

#### Q19 — `out_of_corpus`

**Domanda:** How did the WannaCry ransomware exploit SMBv1 EternalBlue and how did its kill switch domain work?

**Atteso:** Fuori corpus (astensione)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `playbook_app_consent__044` (score=0.016393) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-app-consent
- `[2]` `mitre_T1059_001_powershell__045` (score=0.016393) — https://attack.mitre.org/techniques/T1059/001/
- `[3]` `playbook_password_spray__001` (score=0.016129) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-password-spray
- `[4]` `mitre_T1566_001_phishing__024` (score=0.016129) — https://attack.mitre.org/techniques/T1566/001/
- `[5]` `playbook_app_consent__019` (score=0.015873) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-app-consent

**Risposta attesa:** I cannot answer this based on the provided documents.

**Risposta generata (`llama3.1:8b`):**

```text
I cannot answer this question based on the provided documents.
```

**Flag di verifica:** `abstained_correctly=True`

---

#### Q20 — `out_of_corpus`

**Domanda:** What is the rule header syntax for writing a custom alert rule in Snort or Suricata IDS?

**Atteso:** Fuori corpus (astensione)

**Chunk recuperati (`hybrid`, top 5):**
- `[1]` `playbook_password_spray__037` (score=0.028992) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-password-spray
- `[2]` `playbook_password_spray__020` (score=0.028612) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-password-spray
- `[3]` `playbook_password_spray__019` (score=0.016393) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-password-spray
- `[4]` `playbook_password_spray__008` (score=0.016393) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-password-spray
- `[5]` `playbook_token_theft__010` (score=0.016129) — https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-token-theft

**Risposta attesa:** I cannot answer this based on the provided documents.

**Risposta generata (`llama3.1:8b`):**

```text
I cannot answer this based on the provided documents.
```

**Flag di verifica:** `abstained_correctly=True`

---
