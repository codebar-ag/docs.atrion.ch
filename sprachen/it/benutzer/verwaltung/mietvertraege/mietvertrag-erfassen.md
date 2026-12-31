---
description: "Registrare un contratto di locazione con l'assistente di atrion: oggetti, conduttore, condizioni, pigione e garanzia in un solo passaggio."
---

# Inserire un contratto di locazione

L'assistente ti guida attraverso tutto ciò che serve a un contratto di locazione, anche quando ne fa parte un posteggio o un locale hobby.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**, per i mandati che vedono.

## Passaggi

1. Apri **Amministrazione › Contratti di locazione › Registra contratto**, oppure fai clic su **Registra contratto** nell'oggetto. Scegli l'inizio della locazione e l'oggetto. I posteggi e i locali accessori li scegli in **Con questi oggetti**: ogni oggetto riceve un contratto proprio, collegato al contratto principale. Con **Avanti** passi al punto successivo.

    ![Scegliere gli oggetti](../../../assets/screenshots/mietvertrag-erfassen/01-objekte.png)

2. Scegli una **Parte esistente**, oppure registra nuovi conduttori con **Persone o ditta**. A partire da due persone atrion crea la comunione con i suoi membri.

    ![Scegliere il conduttore](../../../assets/screenshots/mietvertrag-erfassen/02-mietpartei.png)

3. Controlla il tipo di contratto, la durata determinata, la durata minima, il termine e le scadenze di disdetta. atrion li propone. Spunta **Abitazione familiare** se è il caso.

    ![Controllare le condizioni](../../../assets/screenshots/mietvertrag-erfassen/03-konditionen.png)

4. Controlla la pigione di ogni oggetto; atrion propone la pigione teorica. Indica le spese accessorie una per una, in acconto o a forfait. **Ultima lorda** mostra l'ultima pigione per confronto.

    ![Pigione e spese accessorie](../../../assets/screenshots/mietvertrag-erfassen/04-mietzins.png)

5. Inserisci la garanzia se ne avete concordata una. L'opzione IVA appare solo se l'immobile è optato.

    ![Inserire la garanzia](../../../assets/screenshots/mietvertrag-erfassen/05-kaution.png)

6. Controlla tutto e fai clic su **Attivare**, oppure su **Salva come bozza** se manca ancora qualcosa.

    ![Riepilogo prima dell'attivazione](../../../assets/screenshots/mietvertrag-erfassen/06-zusammenfassung.png)

## Pigione indicizzata e opzione di proroga

Entrambe si trovano nella scheda **Condizioni** del contratto. Le inserisci come le prevede il contratto.

**Contratto indicizzato:** metti la spunta se la pigione segue l'indice nazionale dei prezzi al consumo (art. 269b CO). Compaiono allora i campi della clausola. Lascia vuoto ciò che non è concordato.

| Campo | Significato |
|---|---|
| **Rincaro considerato (%)** | Quanta parte di una variazione dell'indice segue la pigione; atrion propone 100, quindi tutta |
| **Adeguamento nel mese** | Mese dell'anno in cui la pigione viene adeguata, da 1 a 12; vuoto: in qualsiasi mese |
| **Mesi tra due adeguamenti** | Quanto tempo passa almeno fino al prossimo adeguamento |
| **Soglia in punti** | Di quanti punti l'indice deve prima variare |
| **Preavviso di adeguamento** | Con quanto anticipo annunci un adeguamento |
| **Preavviso in** | Se il preavviso si conta in giorni o in mesi; atrion propone i mesi |
| **Pigione netta massima** | Limite superiore al mese |
| **Può scendere sotto la prima pigione** | Se la pigione può scendere sotto quella iniziale |
| **I forfait seguono l'indice** | Se vengono adeguati anche i forfait delle spese accessorie |

Lo stato dell'indice su cui si basa la pigione di oggi non si trova qui, ma nella [base della pigione](mietzinsbasis.md).

**Opzione di proroga:** un'opzione **propria** proroga il contratto alle condizioni note appena il conduttore la esercita. Con una **impropria** dovete ancora concordare le condizioni. Inserisci anche entro quando va esercitata l'opzione (**Da esercitare entro il**), da quale giorno proroga il contratto (**Proroga dal**), di quanti mesi e quante volte.

atrion registra entrambe. Non calcola ancora un adeguamento all'indice, non proroga alcun contratto e non ricorda l'ultimo giorno dell'opzione.

## Note

- Dal punto **Oggetti** in poi il contratto è salvato come bozza. Con **Chiudere, conservare la bozza** continui più tardi: dal contratto con **Continua nell’assistente** o dall'oggetto con **Registra contratto**. **Eliminare la bozza** la cancella con tutti i dati inseriti.
- Un contratto attivo senza pigione conta zero franchi nello specchietto locativo. Il riepilogo indica questi contratti prima dell'attivazione.
- Se all'attivazione manca qualcosa, atrion mostra tutto in una volta. I contratti collegati vengono attivati insieme, tutti o nessuno.
- Con l'attivazione lo sfitto dell'oggetto termina il giorno prima dell'inizio della locazione. Se l'oggetto è già affittato, atrion indica il contratto esistente.
- Il numero è composto dal numero dell'oggetto e da un numero progressivo: **12/101-3** è il terzo contratto dell'oggetto 12/101. Non viene mai riassegnato.
- Da **Attivo** in poi oggetto, tipo di contratto e inizio della locazione sono bloccati. Li modifichi con **Modificare i dati di base** e indichi il motivo.
- All'attivazione il contratto riprende denominazione, locali accessori e uso comune [dall'oggetto](../bestand/objekt-mietvertrag.md). Le modifiche successive all'oggetto non cambiano il contratto, a meno che tu non faccia clic su **Riprendere di nuovo dall'oggetto**.
- Dopo la vendita dell'immobile il contratto continua con il nuovo proprietario (art. 261 CO). Il contratto conserva il locatore dell'inizio; sotto compare **Locatore attuale** non appena è un altro. I [documenti](../dokumente/dokument-erzeugen.md) indicano quello del giorno in cui li crei.
- Il numero del conduttore del sistema precedente si trova sotto **Numero conduttore precedente**; finché è vuoto, **Altri dati** mostra il campo; la ricerca trova il contratto anche così.
- Una bozza che hai inserito tu la elimini nell'assistente. Ogni altra bozza la rimuove un atrion Administrator con **Eliminare l'inserimento errato**.
- Tramite l'interfaccia: `lease_capture`, `lease_create`, `lease_update` e `lease_activate`.
