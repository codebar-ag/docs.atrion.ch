---
description: "Nell'app Qualità dei dati, stabilire quali controlli funzionano e con quale frequenza, e avviare subito un controllo."
---

# Impostare i controlli

Stabilire quali controlli atrion esegue in background e con quale frequenza, e avviare subito un controllo.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**. Gli **atrion User** vedono i controlli ma non li modificano.

## Passaggi

1. Apri **Qualità dei dati › Impostazioni › Controlli**. La tabella mostra ogni controllo con categoria, fonte, intervallo, ultima esecuzione e numero di risultati attivi. L'interruttore **Attivo** attiva o disattiva un controllo direttamente nella tabella.

    ![Apri Qualità dei dati › Impostazioni › Controlli](../../assets/screenshots/pruefungen-einstellen/01-liste.png)

2. Clicca un controllo. Qui scegli l'**Intervallo** (giornaliero, settimanale o mensile) e, per i controlli presso un servizio come ZEFIX o il REA, i **Record per esecuzione**. **Controlla ora** avvia subito il controllo, **Risultati attivi** apre i suoi risultati.

    ![Un controllo con intervallo e Controlla ora](../../assets/screenshots/pruefungen-einstellen/02-pruefung.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1256546869?dnt=1&title=0&byline=0&portrait=0" title="Video: Impostare i controlli" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Ogni ora atrion guarda quali controlli sono dovuti e li esegue. La prossima esecuzione di un controllo è indicata in **Prossima esecuzione**.
- I controlli presso un servizio controllano per ogni esecuzione solo tanti record quanti indicati in **Record per esecuzione**, e continuano all'esecuzione successiva.
- Se un'esecuzione non è riuscita, per esempio perché un servizio non era raggiungibile, l'errore compare sul controllo. Il filtro **Con errore** mostra tutti questi controlli.
- I controlli presso ZEFIX richiedono l'accesso a ZEFIX nelle impostazioni e sono disattivati all'inizio. Cosa trova ogni controllo è indicato in [Qualità dei dati](index.md).
