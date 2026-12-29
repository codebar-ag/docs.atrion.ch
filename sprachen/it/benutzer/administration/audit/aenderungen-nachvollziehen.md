---
description: "Ricostruire le modifiche in atrion: nel log dell'audit persona, ora, canale, record, valore precedente e nuovo di ogni modifica."
---

# Ricostruire le modifiche

Vedere per ogni modifica chi ha cambiato quale valore, quando, come e per quale via, e consultare tutte le altre voci dell'audit.

## Chi può farlo

Le persone con il diritto **Audit: Lettura**. L'account di amministrazione lo ha fin dall'inizio.

## Passaggi

1. Apri **Audit › Log**. L'elenco mostra tutte le voci degli ultimi 7 giorni in un unico elenco: **Modifiche**, **Eventi** come gli accessi, **Job** (esecuzioni di azioni pianificate) e **Accessi in lettura sensibili**. Ogni riga ha ora, tipo, testo, risultato, persona e **Canale**, per esempio l'interfaccia, l'API, MCP o un'azione pianificata. Con i filtri del campo di ricerca scegli i tipi, il canale, la gravità o il periodo, e raggruppi per tipo, persona, modello o giorno.

    ![Apri Audit › Log](../../../assets/screenshots/aenderungen-nachvollziehen/01-liste.png)

2. Apri una modifica. La scheda **Precedente/nuovo** mostra il valore precedente e quello nuovo di ogni campo, per i record collegati il nome seguito dal numero interno tra parentesi. **Aprire il record** porta al record modificato, **Aprire la richiesta** alla richiesta in cui è avvenuta la modifica.

    ![Apri una modifica](../../../assets/screenshots/aenderungen-nachvollziehen/02-eintrag.png)

## Note

- All'inizio l'elenco nasconde le **Richieste** (ogni chiamata nell'interfaccia e tramite le interfacce), perché sono la maggior parte delle voci. Le aggiungi con il filtro **Richieste**. Le chiamate tramite REST e MCP figurano con il nome della loro operazione, per esempio `mandate.create`; la route è nella colonna **Dettaglio**, che aggiungi con l'icona a destra dell'intestazione dell'elenco.
- Un'esecuzione di prova tramite le interfacce porta l'aggiunta «(esecuzione di prova)», per esempio `batch (esecuzione di prova)`, perché non ha salvato nulla. I filtri **Esecuzione di prova** e **Senza esecuzioni di prova** mostrano solo le esecuzioni di prova o le nascondono.
- Se qualcuno modifica un record più volte in un passaggio, c'è una sola modifica con il primo valore precedente e l'ultimo nuovo. Se la modifica è stata causata da un'altra operazione, per esempio la creazione di un'azienda, questa figura in **Attivato da**.
- Le modifiche di un singolo record le vedi anche direttamente nella sua scheda [Cronologia](../../im-alltag/datensaetze-bearbeiten/verlauf-ansehen.md).
- Gli accessi in lettura sono registrati senza valori dei campi. Se una richiesta ha letto dei record, la sua scheda **Visualizzato** li indica; altrimenti la scheda non appare. **Metodo** riporta il nome dell'elenco letto, per esempio `contact.address_list` per l'elenco degli indirizzi. Vale anche per i programmi che leggono tramite REST o MCP: lì vedi inoltre il client e l'operazione. L'audit non memorizza mai segreti come le password.
