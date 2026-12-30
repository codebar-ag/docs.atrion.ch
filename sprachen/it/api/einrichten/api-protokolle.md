---
description: "Ricostruire le chiamate all'API REST di atrion: ogni richiesta e ogni connessione OAuth nel log dell'audit, con client, persona e risultato."
---

# Ricostruire le chiamate API

Vedere quali programmi hanno inviato quali richieste ad atrion tramite l'API REST e quando hanno ottenuto un token.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**. Nel log dell'audit vedono solo le chiamate tramite REST e MCP e le connessioni, non il resto dell'audit.

## Passaggi

1. Apri l'app **API**. In fondo alla **Panoramica** ci sono i pulsanti **Chiamate** e **Connessioni**.

    ![Apri l'app API](../../assets/screenshots/api-protokolle/01-uebersicht.png)

2. Fai clic su **Chiamate**. atrion apre il log dell'audit con le **Chiamate REST** degli ultimi 7 giorni: data e ora, operazione, risultato, persona e canale. L'operazione è nella colonna **Testo**, per esempio `mandate.create`. Gli errori sono in rosso. Quale programma ha effettuato la chiamata lo vedi nella colonna **Client**, che aggiungi con l'icona a destra dell'intestazione dell'elenco. Con il campo di ricerca restringi ulteriormente.

    ![Fai clic su Chiamate](../../assets/screenshots/api-protokolle/02-aufrufe.png)

3. Nella panoramica fai clic su **Connessioni**. L'elenco mostra gli ultimi 30 giorni: quando un programma ha ottenuto un token, quando un client è stato creato, modificato o disattivato, quando una persona ha collegato o scollegato un'app, gli accessi rifiutati, i limiti di richieste superati e le esecuzioni di prova.

    ![Fai clic su Connessioni](../../assets/screenshots/api-protokolle/03-verbindungen.png)

## Note

- Rimuovi il filtro **Ultimi 7 giorni** o **Ultimi 30 giorni** per vedere le voci più vecchie.
- Le chiamate di un singolo programma si aprono con il pulsante **Chiamate** in alto nel suo [client API](api-client-anlegen.md).
- I log non contengono token né contenuti delle richieste. L'indirizzo è nella colonna **Dettaglio**, da aggiungere allo stesso modo, e solo come modello, senza numeri né parametri.
- Un'esecuzione di prova e una voce non riuscita di una chiamata cumulativa non lasciano eventi aziendali, perché non è stato salvato nulla. La chiamata stessa è nell'elenco, un'esecuzione di prova con l'aggiunta «(esecuzione di prova)», per esempio `batch (esecuzione di prova)`. Con i filtri **Esecuzione di prova** e **Senza esecuzioni di prova** mostri solo queste o le nascondi. Una chiamata cumulativa come esecuzione di prova figura inoltre in **Connessioni** come **Esecuzione di prova**, con il numero di voci e di errori.
- Gli eventi indicano un client e gli altri record con il loro codice o numero, mai con un numero interno del database.
- Se una modifica a un client API, a un client OAuth o a un'app collegata non può essere registrata, atrion la rifiuta.
- Le voci non vengono mai eliminate.
- Un clic su una riga apre la chiamata. Ciò che ha modificato e letto, e cos'altro è successo nella stessa sessione, atrion lo mostra solo a chi ha il diritto **Audit: Lettura**.
- Le chiamate degli assistenti IA si trovano in [Ricostruire le chiamate MCP](../../mcp/einrichten/mcp-protokolle.md).
- L'elenco fa parte dell'[audit](../../benutzer/administration/audit/aenderungen-nachvollziehen.md). Chi ha il diritto **Audit: Lettura** vi trova anche, in **Audit › Log**, cosa hanno fatto le persone nell'interfaccia.
