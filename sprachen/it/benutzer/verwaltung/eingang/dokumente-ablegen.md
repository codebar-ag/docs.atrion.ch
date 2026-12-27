---
description: "Archiviare documenti nella posta in arrivo di atrion: caricarli, verificarli nell'elenco Elabora, riconoscerli di nuovo e archiviarli."
---

# Archiviare documenti

Carica i documenti nella **Posta in arrivo**. atrion li legge. Sotto **Elabora** vedi cosa è pronto e dove manca qualcosa.

## Chi può farlo

Le persone con il ruolo **atrion Posta in arrivo: archiviare**. Archiviano nei mandati che vedono.

## Passaggi

1. Apri **Posta in arrivo** e fai clic su **Carica**. Trascina i file su **Trascina qui i documenti**, oppure fai clic lì e sceglili. Quando sono tutti caricati, la finestra si chiude e i documenti sono nell'elenco **Elabora**.

    ![Caricare documenti nella posta in arrivo](../../../assets/screenshots/dokumente-ablegen/01-hochladen.png)

2. Nell'elenco **Elabora** ci sono tutti i documenti non ancora archiviati. Lo **Stato** dice a che punto sono. Seleziona i documenti con lo stato **Pronto** con le caselle a sinistra e fai clic su **Archivia**.

    ![L'elenco Elabora con lo stato di ogni documento](../../../assets/screenshots/dokumente-ablegen/02-verarbeiten.png)

3. Se manca qualcosa, fai clic sul documento. A sinistra lo vedi con i passaggi evidenziati, a destra i dati. Se corrispondono più oggetti, ne scegli uno con un clic. Una parte la confermi sempre tu: confronta il nome nel documento con la proposta e fai clic su di essa.

    ![Confermare la parte di una disdetta](../../../assets/screenshots/dokumente-ablegen/03-partei-bestaetigen.png)

4. Quando c'è tutto, compare **Pronto da archiviare**. Verifica il nome e fai clic su **Archivia**. Il documento riceve un riferimento ed è nella scheda **Documenti** del mandato, dell'immobile e dell'oggetto.

    ![Una disdetta è pronta da archiviare](../../../assets/screenshots/dokumente-ablegen/04-bereit.png)

5. Se qualcosa è nel posto sbagliato, togli il filtro nella ricerca, apri il documento archiviato e fai clic su **Riprendere**. È di nuovo sotto **Elabora** e mantiene il suo riferimento.

    ![Un documento archiviato automaticamente](../../../assets/screenshots/dokumente-ablegen/05-abgelegt.png)

## Lo stato

| Stato | Che cosa significa |
|---|---|
| **In corso** | atrion sta ancora leggendo il documento o aspetta il provider di IA. |
| **Da verificare** | Un dato manca o è incerto. L'elenco dice quale. |
| **Pronto** | C'è tutto ed è chiaro. Puoi archiviarlo. |
| **Archiviato** | Il documento è nel mandato. |

## Note

- atrion ricorda il conto e il numero cliente dei documenti che archivi. Per il documento successivo con lo stesso numero propone lo stesso mandato.
- Se atrion ha letto male un documento, fai clic su **Riconosci di nuovo**, nel documento o nell'elenco per più documenti insieme. atrion lo legge allora più a fondo. Ciò che hai inserito tu resta.
- Se nell'elenco selezioni anche documenti non pronti, atrion archivia solo gli altri e nomina i restanti con il motivo.
- Vanno bene PDF, scansioni e foto in tedesco, francese e italiano. Puoi archiviare anche altri file; atrion non li legge.
- Se un documento riguarda tutto l'immobile e non un oggetto, fai clic sulla proposta corrispondente alla riga dell'oggetto.
- Se il documento porta un riferimento di atrion, per esempio un contratto firmato, atrion propone **Nuova versione di**. Il riferimento resta, e anche le versioni precedenti.
- Se lo stesso file arriva una seconda volta, atrion lo segnala.
- **Scarta** serve per la pubblicità e la posta recapitata per errore.
- Tramite l'interfaccia: `inbox_entry_create`, `inbox_entry_update`, `inbox_entry_file` e `inbox_entry_take_back`.
