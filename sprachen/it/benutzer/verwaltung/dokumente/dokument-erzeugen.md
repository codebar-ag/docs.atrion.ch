---
description: "Generare un documento in atrion: scegliere un modello, controllare il PDF, archiviarlo e aggiungere più tardi la versione firmata."
---

# Generare un documento

atrion riempie un modello con i dati del record e archivia il PDF con la carta intestata dell'amministrazione.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**, per i mandati che vedono.

## Passaggi

1. Fai clic su **Generare** nella scheda **Documenti** e scegli il **Modello**. Per una parte scegli anche il mandato di cui vale la carta intestata.

    ![Scegliere il modello](../../../assets/screenshots/dokument-erzeugen/01-vorlage.png)

2. **Anteprima** mostra il PDF finito. Se manca un dato, è indicato sopra l'anteprima; senza di esso non nasce alcun documento.

    ![Anteprima del documento](../../../assets/screenshots/dokument-erzeugen/02-vorschau.png)

3. **Generare e archiviare** archivia il PDF. Il riferimento è anche sulla pagina. Quando il documento torna firmato, aggiungi la scansione con **Aggiungere la versione firmata**.

    ![Il documento archiviato](../../../assets/screenshots/dokument-erzeugen/03-abgelegt.png)

## Note

- Un documento generato non cambia mai, anche se più tardi modifichi il modello o i dati.
- Puoi scegliere solo modelli rilasciati (vedi [Modelli di documenti](dokumentvorlagen.md)).
- Una lettera va all'indirizzo di corrispondenza della parte, altrimenti al suo indirizzo principale. Se la posta va a un rappresentante, nella finestra compare «c/o».
- Come locatore il documento indica chi possiede l'immobile alla **Data** del documento, non chi lo possedeva all'inizio della locazione. Dopo una vendita, una lettera sullo stesso contratto indica quindi il nuovo proprietario, dal suo primo giorno. L'anteprima mostra lo stesso.
- I PDF sono nel formato di archiviazione PDF/A.
- Tramite l'interfaccia: `document_generate` e `document_add_signed`.
