# MSTCB — Note di sicurezza

## Dati trattati

MSTCB legge localmente stringhe di testo rese disponibili dall'interfaccia Teams Web o Teams Desktop. Il confronto con le parole chiave e la deduplicazione avvengono sul dispositivo. I log contengono l'origine e un estratto limitato del testo quando viene rilevata una corrispondenza.

La modalità Web usa un profilo Chromium dedicato in `~/.mstcb/teams-web-profile`. Tale profilo può contenere cookie, token di sessione e altri dati di autenticazione gestiti dal browser. Non copiarlo, pubblicarlo o includerlo in archivi da condividere.

## Comunicazioni di rete

Il codice MSTCB non implementa upload del contenuto dei messaggi, telemetria remota o chiamate Microsoft Graph. Tuttavia, Teams e YouTube continuano a comunicare con i propri servizi tramite la rete, come previsto dal loro normale funzionamento. Non considerare il computer o l'applicazione completamente offline.

## Precauzioni

- Scarica e avvia MSTCB soltanto da una fonte che ritieni attendibile.
- Esamina il codice sorgente e le dipendenze prima dell'esecuzione.
- Proteggi l'account locale e il profilo Chromium dedicato.
- Non condividere log o profili browser senza averne verificato il contenuto.
- Rispetta le policy del luogo di lavoro e le norme sulla riservatezza delle comunicazioni.
- Non inserire password o token in `config/settings.yaml` o in file di progetto.

## Limiti

Gli adattatori leggono contenuti esposti dall'interfaccia e possono smettere di funzionare dopo aggiornamenti di Teams. La copertura non è completa né garantita. MSTCB non è un prodotto Microsoft e non usa API ufficiali per enumerare tutte le conversazioni.

## Segnalazione

Prima di segnalare un problema, raccogli la versione del sistema operativo, la versione di Python, la modalità interessata e un estratto dei log depurato da nomi, messaggi, URL privati, cookie e token.
