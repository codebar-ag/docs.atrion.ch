---
description: "Nell'app Qualità dei dati, stabilire quali controlli funzionano e con quale frequenza, e avviare subito uno o più controlli."
---

# Impostare i controlli

Stabilire quali controlli atrion esegue in background e con quale frequenza, e avviare subito dei controlli.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**. Gli altri non vedono la voce di menu.

## Passaggi

1. Apri **Qualità dei dati › Configurazione › Controlli**. La tabella mostra ogni controllo con categoria, fonte, intervallo, ultima esecuzione e numero di risultati attivi. L'interruttore **Attivo** attiva o disattiva un controllo direttamente nella tabella.

    ![Apri Qualità dei dati › Configurazione › Controlli](../../assets/screenshots/pruefungen-einstellen/01-liste.png)

2. Per avviare subito dei controlli, selezionali con le caselle a sinistra e clicca in alto su **Controlla ora**. Vengono eseguiti in background, anche quelli disattivati; i loro risultati compaiono non appena sono terminati.

    ![Seleziona dei controlli e clicca su Controlla ora](../../assets/screenshots/pruefungen-einstellen/02-auswahl.png)

3. Clicca un controllo. Qui scegli l'**Intervallo** (giornaliero, settimanale o mensile) e, per i controlli che interrogano un registro online (ZEFIX, registro IDI, REA), i **Record per esecuzione**, da 1 a 1000. **Controlla ora** avvia solo questo controllo: se interroga un registro online, viene eseguito in background, altrimenti la pagina attende che sia terminato. **Risultati attivi** apre i suoi risultati.

    ![Un controllo con intervallo e Controlla ora](../../assets/screenshots/pruefungen-einstellen/03-pruefung.png)

## Note

- Ogni ora atrion guarda quali controlli sono dovuti e li esegue. La prossima esecuzione di un controllo è indicata in **Prossima esecuzione**.
- I controlli che interrogano un registro online vengono sempre eseguiti in background e a parti: dopo tanti record quanti indicati in **Record per esecuzione**, atrion salva i risultati e continua finché c'è tempo. L'esecuzione successiva controlla il resto.
- Se un'esecuzione non è riuscita, per esempio perché un servizio non era raggiungibile, l'errore compare sul controllo. Il filtro **Con errore** mostra tutti questi controlli.
- Lo stesso è possibile tramite REST e MCP: `quality_check_update` modifica **Attivo**, l'intervallo e i record per esecuzione, `quality_check_run` avvia un controllo.
- **Indirizzi postali** richiede l'elenco delle vie della Posta. Finché non è caricato, il controllo non controlla nulla e mostra un errore invece di segnalare ogni indirizzo come sconosciuto; vedi [Località e comuni](../stammdaten/l10n_ch_locality.md#impostazioni).
- I controlli presso ZEFIX richiedono l'accesso a ZEFIX nelle impostazioni e sono disattivati all'inizio. Cosa trova ogni controllo è indicato in [Qualità dei dati](index.md).
