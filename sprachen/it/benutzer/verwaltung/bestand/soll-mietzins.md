---
description: "Registrare e modificare la pigione teorica di un oggetto in atrion e confrontare le pigioni di un immobile, anche per molti oggetti insieme."
---

# Pigione teorica

La pigione teorica dice quanto deve costare un oggetto al mese: pigione netta e spese accessorie, da un certo giorno. Vale che l'oggetto sia locato o no.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**. Solo un **atrion Administrator** elimina un inserimento errato.

## Passaggi

1. Apri l'oggetto sotto **Amministrazione › Patrimonio immobiliare › Oggetti** e scegli la scheda **Pigione**. Vedi la pigione teorica di oggi con le sue componenti e, sotto, tutte quelle passate e future.

    ![Scheda Pigione di un oggetto](../../../assets/screenshots/soll-mietzins/01-reiter.png)

2. Fai clic su **Nuova pigione teorica**, imposta **Valido dal** e inserisci gli importi al mese. Gli importi di oggi sono già ripresi. Con **Salva** la pigione teorica precedente termina il giorno prima.

    ![Nuova pigione teorica](../../../assets/screenshots/soll-mietzins/02-neuer-soll-mietzins.png)

3. **Amministrazione › Patrimonio immobiliare › Pigioni teoriche** mostra tutti gli oggetti con superficie, pigione netta, spese accessorie, pigione lorda e pigione netta per m² e anno. Per un solo immobile usa il pulsante **Pigioni teoriche** nell'immobile. Il filtro **Senza pigione teorica** mostra cosa manca ancora.

    ![Elenco delle pigioni](../../../assets/screenshots/soll-mietzins/03-mietzinse.png)

4. Per più oggetti seleziona le righe e fai clic su **Registrare le pigioni teoriche**. Compili una riga per oggetto; **Valido dal** vale per tutte. Vengono salvate tutte le righe o nessuna; quelle che non modifichi restano come sono.

    ![Registrare le pigioni teoriche di più oggetti](../../../assets/screenshots/soll-mietzins/04-mehrere-erfassen.png)

## Note

- In un dato giorno vale al massimo una pigione teorica. Quelle precedenti restano.
- Quando l'immobile o l'oggetto termina, atrion archivia le pigioni teoriche che varrebbero solo dopo.
- Correggi un importo o un giorno sbagliato nella scheda **Pigione** con l'icona **Correggi** (matita) nella riga e indichi il motivo. L'icona accanto, **Termina**, imposta l'ultimo giorno. Il nome appare quando punti l'icona con il mouse. Uno sconto è un importo positivo e viene dedotto.
- Senza superficie il prezzo per m² resta vuoto.
- Nella scheda **Pigione** mostri le **Spese accessorie** con l'icona a destra nell'intestazione dell'elenco.
- Registri fino a 500 oggetti alla volta. Per Excel seleziona le righe e poi **Azioni › Esporta**, vedi [Esportare](../../im-alltag/daten-austauschen/exportieren.md).
- Tramite l'interfaccia: `target_rent_create`, `target_rent_create_many`, `target_rent_end` e `target_rent_correct`.
