---
description: "Disdire un contratto in atrion: prossima scadenza da termine e scadenze di disdetta, abitazione familiare, uscita, ritiro e successore."
---

# Disdire un contratto di locazione

Inserisci quando è stata ricevuta la disdetta e atrion calcola la prossima scadenza possibile.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**, per i mandati che vedono.

## Passaggi

1. Apri il contratto e fai clic su **Disdire**. Sotto **Disdetto da** scegli chi disdice e controlla **Ricevuta il**, che indica la data odierna. atrion propone la scadenza: con un termine di tre mesi e scadenze a fine marzo, giugno e settembre, la ricezione il 15 aprile dà il 30 settembre. I contratti collegati si trovano sotto **Disdire anche**.

    ![Disdire un contratto](../../../assets/screenshots/mietvertrag-kuendigen/01-kuendigen.png)

2. Fai clic su **Disdire il contratto di locazione**. La disdetta compare nella scheda **Condizioni**.

    ![Contratto disdetto](../../../assets/screenshots/mietvertrag-kuendigen/02-gekuendigt.png)

3. Con **Uscita** inserisci il giorno della riconsegna e il nuovo indirizzo. **Registrare il successore** apre un nuovo contratto per l'oggetto che inizia il giorno dopo.

    ![Uscita con nuovo indirizzo](../../../assets/screenshots/mietvertrag-kuendigen/03-auszug.png)

## Note

| Regola | Che cosa fa atrion |
|---|---|
| Termine minimo: 3 mesi per le abitazioni, 6 mesi per i locali commerciali, 2 settimane per i posteggi affittati separatamente (art. 266c a 266e CO) | Propone il termine e rifiuta uno più breve |
| Il locatore disdice con il modulo ufficiale del Cantone (art. 266l CO) | Chiede se è stato utilizzato |
| Abitazione familiare: se disdice il conduttore, il partner dà il suo consenso (art. 266m CO) | Richiede il consenso |
| Abitazione familiare: se disdice il locatore, la disdetta va notificata separatamente a entrambi (art. 266n CO) | Richiede entrambe le date di ricezione |

- Una scadenza anteriore è possibile, ma richiede una motivazione.
- Fino all'ultimo giorno il contratto ha lo stato **Disdetto**, poi **Terminato**. Il filtro **Disdetto, senza successore** mostra dove cerchi ancora un conduttore. Se esiste già un contratto successivo, **Aprire il successore** ti ci porta.
- Se consegni la gestione dell'immobile e il conduttore resta, non disdire: consegni il contratto quando termini l'immobile, vedi [Terminare un immobile](../bestand/index.md#terminare-un-immobile). Fino all'ultimo giorno compreso puoi ancora disdirlo. Poi ha lo stato **Gestione consegnata**; se il conduttore disdice solo allora, i tre passi necessari sono descritti nello stesso punto.
- Finché il contratto è in corso, annulli la disdetta con **Ritirare la disdetta** e indichi il motivo.
- Se un contratto è già terminato, per esempio uno ripreso dal vecchio sistema, registralo come bozza e clicca su **Registra come terminato**. Funziona anche se l'oggetto è già stato riaffittato: il contratto lo occupa solo fino al suo ultimo giorno. Se si sovrappone a un altro contratto, atrion lo rifiuta e indica quale.
- Se un contratto collegato continua da solo, entrambi i contratti mostrano un avviso.
- Se le scadenze di disdetta usuali sono diverse, inseriscile sull'immobile.
- In **Amministrazione › Contratti di locazione › Scadenze** vedi tutte le date in arrivo: contratti disdetti, contratti a tempo determinato e fine delle durate minime.
- Se la durata minima finisce lo stesso giorno per entrambe le parti, **Scadenze** mostra una sola riga: **Fine della durata minima**. Altrimenti sono due, e ognuna indica prima per chi vale, per esempio **Conduttore: fine della durata minima**.
- atrion non crea ancora la lettera di disdetta e il modulo ufficiale.
