---
description: "Nell'app Qualità dei dati, stabilire quali controlli funzionano e con quale frequenza, e avviare subito uno o più controlli."
---

# Impostare i controlli

Stabilire quali controlli atrion esegue in background e con quale frequenza, e avviare subito dei controlli.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**. Gli **atrion User** vedono i controlli ma non li modificano.

## Passaggi

1. Apri **Qualità dei dati › Configurazione › Controlli**. La tabella mostra ogni controllo con categoria, fonte, intervallo, ultima esecuzione e numero di risultati attivi. L'interruttore **Attivo** attiva o disattiva un controllo direttamente nella tabella.

    ![Apri Qualità dei dati › Configurazione › Controlli](../../assets/screenshots/pruefungen-einstellen/01-liste.png)

2. Per avviare subito dei controlli, selezionali con le caselle a sinistra e clicca in alto su **Controlla ora**. Vengono eseguiti in background, anche quelli disattivati; i loro risultati compaiono non appena sono terminati.

    ![Seleziona dei controlli e clicca su Controlla ora](../../assets/screenshots/pruefungen-einstellen/02-auswahl.png)

3. Clicca un controllo. Qui scegli l'**Intervallo** (giornaliero, settimanale o mensile) e, per i controlli presso un servizio come ZEFIX o il REA, i **Record per esecuzione**. **Controlla ora** avvia subito solo questo controllo e attende che sia terminato, **Risultati attivi** apre i suoi risultati.

    ![Un controllo con intervallo e Controlla ora](../../assets/screenshots/pruefungen-einstellen/03-pruefung.png)

## Note

- Ogni ora atrion guarda quali controlli sono dovuti e li esegue. La prossima esecuzione di un controllo è indicata in **Prossima esecuzione**.
- I controlli presso un servizio controllano per ogni esecuzione solo tanti record quanti indicati in **Record per esecuzione**, e continuano all'esecuzione successiva.
- Se un'esecuzione non è riuscita, per esempio perché un servizio non era raggiungibile, l'errore compare sul controllo. Il filtro **Con errore** mostra tutti questi controlli.
- I controlli presso un servizio lento è meglio avviarli dall'elenco: lì vengono eseguiti in background e puoi continuare a lavorare.
- **Indirizzi postali** richiede l'elenco delle vie della Posta. Finché non è caricato, il controllo non controlla nulla e mostra un errore invece di segnalare ogni indirizzo come sconosciuto; vedi [Località e comuni](../stammdaten/l10n_ch_locality.md#impostazioni).
- I controlli presso ZEFIX richiedono l'accesso a ZEFIX nelle impostazioni e sono disattivati all'inizio. Cosa trova ogni controllo è indicato in [Qualità dei dati](index.md).
