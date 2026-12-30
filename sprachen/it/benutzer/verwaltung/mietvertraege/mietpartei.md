---
description: "Conduttore in atrion: coppia, comunità abitativa o ditta come una parte, responsabilità solidale, fideiussione e cambio di conduttore."
---

# Conduttore e fideiussione

Ogni giorno un contratto ha esattamente un conduttore: una persona, una ditta o una comunità come una coppia o una comunità abitativa.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**, per i mandati che vedono.

## Passaggi

1. Apri il contratto e la scheda **Conduttore**. Vedi i membri, tutti i conduttori finora e dove vanno lettere e fatture.

    ![Scheda Conduttore con i membri](../../../assets/screenshots/mietpartei/01-reiter.png)

2. Se un'altra parte subentra nel contratto, ad esempio una persona dopo una separazione, fai clic su **Cambia conduttore**. Scegli il nuovo conduttore, la data e il motivo. Il precedente termina il giorno prima.

    ![Cambiare conduttore](../../../assets/screenshots/mietpartei/02-wechsel.png)

3. Fai clic su **Aggiungi fideiussione** e scegli chi garantisce, oltre all'importo e alla validità.

    ![Aggiungere una fideiussione](../../../assets/screenshots/mietpartei/03-buergschaft.png)

4. Quando una fideiussione termina, fai clic su **Termina** nella sua riga e scegli l'ultimo giorno e il motivo, per esempio perché il locatore la libera. Resta nella cronologia.

    ![Terminare una fideiussione con un motivo](../../../assets/screenshots/mietpartei/04-buergschaft-beenden.png)

## Note

- Se qualcuno entra in una comunità abitativa o la lascia, modifichi i membri della [parte](../kontakte-und-parteien/parteien.md) con la data. Il contratto resta lo stesso.
- I membri di una comunità rispondono solidalmente. Se è concordato diversamente, togli nella bozza la spunta a **Responsabilità solidale**.
- Chi risponde come conduttore non può anche garantire.
- Correggi importo, date o motivo di una fideiussione con **Correggi** nella sua riga e una nota.
- Se cambia il conduttore del contratto principale, i contratti collegati lo seguono. Se ne togli uno dall'elenco, mantiene il suo conduttore e non è più collegato.
- Uno [sconto personale](mietzins.md#note) vale solo per il conduttore precedente. Con il cambio atrion inserisce da quel giorno una pigione senza sconto.
- Lettere e fatture vanno all'indirizzo del conduttore. Sotto **Lettere a** e **Fatture a** scegli invece l'oggetto o un contatto.
- Tramite l'interfaccia: `lease_change_tenant`, `lease_guarantee_create` e `lease_guarantee_end`.
