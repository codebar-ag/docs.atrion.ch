---
description: "Gestire la garanzia locativa di un contratto in atrion: importo concordato, pagamento, banca o assicurazione e liberazione dopo l'uscita."
---

# Garanzia locativa

Per ogni contratto vedi quale garanzia è concordata, prestata e liberata.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**, per i mandati che vedono.

## Passaggi

1. Apri il contratto e la scheda **Garanzia locativa** e fai clic su **Aggiungere una garanzia**. Scegli il tipo, inserisci l'importo concordato e indica la banca con l'IBAN o l'assicurazione con il numero di polizza.

    ![Aggiungere una garanzia locativa](../../../assets/screenshots/kaution/01-vereinbart.png)

2. Quando il denaro è arrivato, fai clic nella riga sull'icona **Inserire un pagamento** e inserisci data e importo. Lo stato passa a **Prestata in parte** o **Prestata**.

    ![Inserire il pagamento di una garanzia](../../../assets/screenshots/kaution/02-zahlung.png)

3. Dopo l'uscita fai clic nella riga sull'icona **Liberare la garanzia** e ripartisci la garanzia tra conduttore e locatore. Insieme danno l'importo prestato.

    ![Liberare una garanzia](../../../assets/screenshots/kaution/03-freigeben.png)

## Note

- Ci sono cinque tipi: garanzia in contanti, conto di garanzia, garanzia bancaria, assicurazione della garanzia e quota sociale.
- Il nome di un'icona appare quando vi passi sopra con il mouse. L'icona a destra nell'intestazione dell'elenco mostra la banca o l'assicurazione e la data del pagamento.
- Se una garanzia è stata ripresa e nessuno sa più quando è stata versata, **Prestata il** resta vuoto. Vale comunque come prestata. L'app [Qualità dei dati](../../datenqualitaet/index.md) indica il contratto in **Giorno della garanzia**. Se trovi il giorno, lo aggiungi alla garanzia con **Modificare i dati di base**. Un nuovo pagamento richiede sempre il suo giorno.
- Per i locali d'abitazione sono ammesse al massimo tre pigioni mensili (art. 257e CO). atrion calcola con la pigione lorda e rifiuta importi superiori finché non è registrato un motivo.
- Se una garanzia è già più alta, per esempio per un accordo precedente o ripresa con l'immobile, inseriscila così com'è. Oltre il massimo la finestra mostra il campo **Motivo del superamento del massimo**: indica lì il perché. Il campo non è pensato per un nuovo accordo. Il motivo compare poi nella garanzia e nella sua cronologia, e l'app [Qualità dei dati](../../datenqualitaet/index.md) non segnala più il contratto. Senza motivo vi figura in **Importo massimo della garanzia**.

    ![Garanzia oltre il massimo con il motivo](../../../assets/screenshots/kaution/04-ueber-dem-hoechstbetrag.png)

- Le quote sociali di una cooperativa d'abitazione non contano per il limite, perché sono capitale della cooperativa e non una garanzia. Vengono rimborsate secondo gli statuti; il filtro **Quote sociali da rimborsare** le mostra dopo la fine del contratto.
- La garanzia appartiene al contratto principale e può coprire anche i contratti collegati. In tal caso le loro pigioni lorde contano per il limite.
- Il denaro va depositato su un conto bancario intestato al conduttore. Per questo atrion mostra un avviso per la garanzia in contanti.
- Tutte le garanzie si trovano sotto **Amministrazione › Contratti di locazione › Garanzie locative**. I filtri **Garanzia in sospeso** e **Garanzia da liberare** mostrano dove c'è qualcosa da fare.
- Se finisce solo la tua gestione, la garanzia resta registrata e non compare in **Garanzia da liberare**: la consegni alla prossima amministrazione, vedi [Terminare un immobile](../bestand/index.md#terminare-un-immobile).
- Annulli una liberazione errata con **Annullare la liberazione** e indichi il motivo.
- Una volta versata la garanzia, ne modifichi tipo, importi e data di pagamento solo con un motivo.
