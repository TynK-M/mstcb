# MSTCB - Microsoft Teams Coffee Break

MSTCB osserva localmente il testo che Teams rende accessibile nell'interfaccia, cerca parole legate al caffè in più lingue e, quando ne trova una, apre un URL YouTube nel browser predefinito del sistema.

## Funzioni

- **Teams Web:** apre una finestra Chromium gestita da Playwright con un profilo dedicato. Al primo avvio effettua manualmente l'accesso a Teams in quella finestra; la sessione viene conservata nel profilo locale `~/.mstcb/teams-web-profile`.
- **Teams Desktop:** prova a leggere i testi esposti dall'interfaccia di accessibilità del client Teams. Su Windows usa UI Automation tramite `pywinauto`; su Linux usa AT-SPI tramite `pyatspi`.
- Le due sorgenti possono essere attive contemporaneamente. Condividono il rilevatore multilingua e un sistema di deduplicazione/cooldown.
- Il programma si avvia manualmente da terminale e si ferma con `Ctrl+C`.
- Il video viene aperto tramite il browser predefinito del sistema (`webbrowser`).

## Limiti importanti: leggere l'interfaccia, non l'intero account

MSTCB **non usa Microsoft Graph, Entra ID, tenant, Microsoft 365 API o credenziali applicative**. Non richiede una registrazione di app Microsoft.

Il monitoraggio è una tecnica di automazione dell'interfaccia, non un'integrazione ufficiale Teams. Di conseguenza:

- vengono rilevati soltanto i messaggi/testi presenti o esposti nell'interfaccia e nell'albero di accessibilità in quel momento;
- non è garantita la copertura di tutte le chat, dei canali, dei messaggi non caricati, delle conversazioni archiviate o delle finestre non accessibili;
- Teams può cambiare il DOM o l'albero di accessibilità con gli aggiornamenti, rendendo necessario aggiornare gli adattatori;
- la modalità Desktop dipende dal client Teams, dal sistema operativo e dalle impostazioni di accessibilità;
- la modalità Web usa un **profilo Chromium separato**, non si collega automaticamente alla sessione già aperta nel browser predefinito. Il browser predefinito viene invece usato per aprire YouTube;
- il primo insieme di testi osservati da ciascuna sorgente viene ignorato per evitare trigger sui messaggi già visibili;
- la deduplicazione è in memoria: si azzera al riavvio;
- YouTube e il browser decidono autonomamente se riprodurre automaticamente l'audio. MSTCB apre il collegamento, ma non può garantire autoplay o volume.

## Requisiti

- Windows 11 oppure una versione recente di Linux con ambiente grafico.
- Python 3.11 o superiore.
- Teams Desktop installato e/o accesso a Teams Web.
- Connessione Internet per usare Teams Web e aprire il video.

## Installazione

### Windows 11

1. Installa Python 3.11+ da <https://www.python.org/downloads/windows/> e abilita l'opzione per aggiungerlo al PATH.
1. Apri PowerShell nella cartella `MSTCB`.
1. Esegui:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\install_windows.ps1
```

### Linux

```bash
chmod +x install_linux.sh
./install_linux.sh
```

Lo script Linux installa anche i componenti AT-SPI di sistema. L'ambiente virtuale viene creato con `--system-site-packages` per rendere disponibile `pyatspi`.

## Configurazione

Apri `config/settings.yaml`:

```yaml
video_url: "https://www.youtube.com/watch?v=INSERISCI_ID_VIDEO"
poll_seconds: 4
browser_mode: true
open_teams_web_automatically: true
desktop_mode: true
ignore_existing_on_first_run: true
cooldown_seconds: 20
```

- `browser_mode`: abilita Teams Web.
- `desktop_mode`: abilita Teams Desktop.
- `open_teams_web_automatically`: apre Teams Web nel profilo Chromium MSTCB.
- `poll_seconds`: intervallo di scansione.
- `cooldown_seconds`: intervallo minimo tra due aperture del video.

Le parole da cercare sono in `config/keywords.yaml`. Il rilevatore normalizza maiuscole e accenti latini e include termini in più alfabeti.

## Primo avvio e uso

### Windows

```powershell
.\.venv\Scripts\python.exe -m app.main
```

### Linux

```bash
source .venv/bin/activate
python -m app.main
```

Se Teams Web è abilitato, si apre una finestra Chromium dedicata. Accedi al tuo account Teams in quella finestra e lasciala aperta. Per la modalità Desktop, avvia anche il client Teams e mantienilo accessibile sul desktop.

Per verificare il rilevatore senza collegarsi a Teams:

```powershell
# Windows
.\.venv\Scripts\python.exe -m app.main --test-keywords
.\.venv\Scripts\python.exe -m app.main --test-video
```

```bash
# Linux
python -m app.main --test-keywords
python -m app.main --test-video
```

## Privacy e sicurezza

Il codice MSTCB non invia il contenuto dei messaggi a servizi di analisi, server propri o API di terze parti. Il testo letto viene elaborato localmente per il rilevamento e registrato solo in forma abbreviata nel log quando si verifica una corrispondenza. Il profilo Chromium contiene i dati di sessione Teams ed è conservato sul computer in `~/.mstcb/teams-web-profile`: proteggi l'account del sistema operativo e non condividere quella cartella.

Questo non significa che il computer sia offline: Teams Web/Teams Desktop e YouTube comunicano normalmente con i rispettivi servizi Microsoft/Google. MSTCB apre Teams Web e YouTube, ma non instrada né controlla il traffico di rete di tali applicazioni.

Non registrare o condividere messaggi di altre persone senza averne titolo e senza rispettare le regole applicabili, le policy aziendali e le aspettative di riservatezza. Usa MSTCB soltanto su account, dispositivi e conversazioni per i quali hai autorizzazione.

## Diagnostica

- Log: `logs/mstcb.log`.
- Se la modalità Desktop non trova Teams, verifica che il client sia aperto e che il sistema esponga i controlli tramite UI Automation/AT-SPI.
- Se Teams Web cambia interfaccia, alcuni selettori potrebbero non funzionare: la lettura del DOM è best-effort.
- Su Linux, se AT-SPI non è disponibile nell'ambiente desktop, la sorgente Desktop segnalerà un errore; Teams Web può comunque funzionare da sola.
- Puoi disabilitare una sorgente impostando il relativo valore (`browser_mode` o `desktop_mode`) a `false`.

## AI

Questo progetto è stato generato con l'aiuto dell'intelligenza artificiale.

## Licensa

Per la licenza fare riferimento a [MIT License](LICENSE).
