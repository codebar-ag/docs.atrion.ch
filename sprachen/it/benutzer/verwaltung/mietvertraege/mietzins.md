---
description: "Gestire la pigione di un contratto in atrion: pigione netta, spese accessorie una per una, scadenza e pigione scalare, anche in anticipo."
---

# Pigione

atrion sa per ogni giorno quale pigione vale e da che cosa è composta.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**, per i mandati che vedono.

## Passaggi

1. Apri il contratto e la scheda **Pigione**. Vedi tutte le pigioni passate, attuali e future con pigione netta, pigione lorda e stato.

    ![Scheda Pigione del contratto](../../../assets/screenshots/mietzins/01-reiter.png)

2. Fai clic su **Nuova pigione**, controlla **Valido dal** (è proposto il primo del mese prossimo) e inserisci gli importi al mese. Sotto indichi ogni voce delle spese accessorie, ad esempio riscaldamento, acqua calda o portineria, come **Acconto** o **Forfait**. La pigione precedente termina il giorno prima.

    ![Nuova pigione con spese accessorie](../../../assets/screenshots/mietzins/02-neuer-mietzins.png)

3. Controlla la pigione e fai clic sul segno di spunta **Rendi definitiva** nella riga.

    ![Pigione definitiva](../../../assets/screenshots/mietzins/03-definitiv.png)

## Note

- Tutte le pigioni dei tuoi mandati si trovano sotto **Amministrazione › Contratti di locazione › Pigioni dei contratti**, se vuoi solo quelle provvisorie.
- Una pigione diventa definitiva solo quando ogni voce delle spese accessorie è indicata. Ciò che il contratto non indica singolarmente non può essere fatturato separatamente.
- Se il contratto prevede un solo forfait per tutto, senza elencare le spese, scegli la voce **Tutte le spese accessorie**, sempre come **Forfait**. Accanto non c'è un secondo forfait; così anche questa pigione può diventare definitiva.
- Se il contratto indica un importo proprio per ogni forfait, inseriscilo in **Importo al mese** nella voce: per tutti i forfait o per nessuno. Insieme gli importi danno il forfait della pigione, altrimenti atrion rifiuta.
- Una nuova pigione riprende i forfait di quella precedente. Se la loro somma resta uguale, restano anche gli importi delle singole voci. Se la somma cambia, atrion riprende solo i nomi e inserisci di nuovo gli importi, se il contratto li indica. Se la nuova pigione non ha forfait, spariscono. Lo stesso vale per `rent_create`.
- **Rifiuti** e **Acque reflue** sono due voci. Se il contratto le indica entrambe, scegli entrambe.
- Uno **Sconto personale** è concordato solo con questo conduttore. Lo inserisci come componente propria della pigione, senza fine. Riduce la pigione netta; accanto compare la **Pigione netta prima dello sconto personale**. Se subentra un [altro conduttore](mietpartei.md), termina da solo il giorno prima, anche nelle pigioni inserite in anticipo. La pigione teorica dell'oggetto non ne ha.
- Correggi una pigione con la matita **Correggi** nella riga e una nota che spiega il perché. La nota è sempre obbligatoria, anche per una pigione provvisoria e tramite l'interfaccia (`note`).
- L'icona a destra nell'intestazione dell'elenco mostra la fine, le spese accessorie, la scadenza e la differenza dalla pigione teorica.
- Inserisci le pigioni future in anticipo, ad esempio per una pigione scalare. Vale solo se il contratto dura almeno tre anni e la pigione aumenta al massimo una volta all'anno (art. 269c CO). atrion avvisa se manca una di queste condizioni.
- Inserire un aumento in atrion non sostituisce il modulo ufficiale.
- Se la pigione si discosta dalla [pigione teorica](../bestand/soll-mietzins.md) dell'oggetto, atrion mostra la differenza.
- Tramite l'interfaccia: `rent_create`, `rent_set_definitive` e `rent_correct`.
