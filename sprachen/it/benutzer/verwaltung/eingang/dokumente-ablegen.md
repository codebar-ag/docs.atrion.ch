---
description: "Archiviare documenti nella posta in arrivo di atrion: trascinarli, verificare le proposte, scegliere parte o oggetto e riprenderli."
---

# Archiviare documenti

Trascina i documenti nella posta in arrivo. atrion li legge e mostra dove vanno. Tu scegli ciò che è ancora aperto.

## Chi può farlo

Le persone con il ruolo **atrion Posta in arrivo: archiviare**. Archiviano nei mandati che vedono.

## Passaggi

1. Apri **Posta in arrivo** e trascina i file su **Trascina qui i documenti**. Sotto **Da verificare** c'è ciò che ti aspetta. Scegli un documento: al centro lo vedi con i passaggi evidenziati, a destra i dati. Se corrispondono più oggetti, ne scegli uno con un clic.

    ![Un rapporto di lavoro nella posta in arrivo con due oggetti possibili](../../../assets/screenshots/dokumente-ablegen/01-eingang.png)

2. Una parte la confermi sempre tu. Confronta il nome nel documento con la proposta e fai clic su di essa.

    ![Confermare la parte di una disdetta](../../../assets/screenshots/dokumente-ablegen/02-partei-bestaetigen.png)

3. Quando c'è tutto, compare **Pronto da archiviare**. Verifica il nome e fai clic su **Archivia**. Il documento riceve un riferimento ed è nella scheda **Documenti** del mandato, dell'immobile e dell'oggetto.

    ![Una disdetta è pronta da archiviare](../../../assets/screenshots/dokumente-ablegen/03-bereit.png)

4. Sotto **Archiviato** vedi gli ultimi documenti e se li ha archiviati atrion (**Automatico**) o se li ha verificati una persona (**Verificato**). Se qualcosa è nel posto sbagliato, fai clic su **Riprendere**. Il documento torna nella posta in arrivo e mantiene il suo riferimento.

    ![Un documento archiviato automaticamente](../../../assets/screenshots/dokumente-ablegen/04-abgelegt.png)

## Note

- Vanno bene PDF, scansioni e foto in tedesco, francese e italiano. Puoi archiviare anche altri file; atrion non li legge.
- Se un documento riguarda tutto l'immobile e non un oggetto, fai clic sulla proposta corrispondente alla riga dell'oggetto.
- Se il documento porta un riferimento di atrion, per esempio un contratto firmato, atrion propone **Nuova versione di**. Il riferimento resta, e anche le versioni precedenti.
- Se lo stesso file arriva una seconda volta, atrion lo segnala.
- **Scarta** serve per la pubblicità e la posta recapitata per errore.
- Tramite l'interfaccia: `inbox_entry_create`, `inbox_entry_update`, `inbox_entry_file` e `inbox_entry_take_back`.
