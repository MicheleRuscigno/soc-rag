"""
Fase 1 - Download dei documenti ufficiali SOC (MITRE ATT&CK, Windows Event ID, Playbook Microsoft).
Scarica le pagine web, estrae il testo principale in Markdown pulito con trafilatura
e salva ogni documento in data/docs/.
"""

from pathlib import Path
import requests
import trafilatura

# Cartella di output relativa alla radice del progetto
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "data" / "docs"

# Header HTTP per evitare blocchi da parte dei server
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) soc-rag-downloader/1.0"
}

# Elenco delle 15 fonti ufficiali: nome file -> URL
SOURCES = {
    "mitre_T1059_001_powershell.md": "https://attack.mitre.org/techniques/T1059/001/",
    "mitre_T1110_brute_force.md": "https://attack.mitre.org/techniques/T1110/",
    "mitre_T1003_001_lsass.md": "https://attack.mitre.org/techniques/T1003/001/",
    "mitre_T1566_001_phishing.md": "https://attack.mitre.org/techniques/T1566/001/",
    "mitre_T1078_valid_accounts.md": "https://attack.mitre.org/techniques/T1078/",
    "win_event_4625_failed_logon.md": "https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625",
    "win_event_4688_process_creation.md": "https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688",
    "win_event_4720_user_created.md": "https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4720",
    "win_event_4672_special_privileges.md": "https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672",
    "win_event_1102_audit_log_cleared.md": "https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-1102",
    "playbook_phishing.md": "https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-phishing",
    "playbook_password_spray.md": "https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-password-spray",
    "playbook_token_theft.md": "https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-token-theft",
    "playbook_app_consent.md": "https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-app-consent",
    "playbook_compromised_app.md": "https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app",
}


def download_all() -> None:
    """Scarica tutte le pagine in SOURCES e salva il testo pulito in data/docs/."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Avvio download di {len(SOURCES)} documenti in: {OUTPUT_DIR}\n")

    for filename, url in SOURCES.items():
        try:
            # 1. Scarica l'HTML della pagina
            response = requests.get(url, headers=HEADERS, timeout=30)
            response.raise_for_status()

            # 2. Estrae il testo principale in formato Markdown mantenendo le tabelle
            #    (passiamo response.content in byte così trafilatura decodifica UTF-8 correttamente)
            text = trafilatura.extract(
                response.content,
                output_format="markdown",
                include_tables=True,
                url=url,
            )

            if not text or not text.strip():
                print(f"[ATTENZIONE] {filename}: nessun testo estratto da {url}")
                continue

            # 3. Prepara il contenuto con SOURCE_URL sulla prima riga e salva su file
            content = f"SOURCE_URL: {url}\n\n{text.strip()}\n"
            out_path = OUTPUT_DIR / filename
            out_path.write_text(content, encoding="utf-8")

            print(f"[OK] {filename:<38} -> {len(content):>7} caratteri")

        except Exception as exc:
            print(f"[ERRORE] {filename}: {exc}")


if __name__ == "__main__":
    download_all()
