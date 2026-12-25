---
description: "Ricostruire le chiamate all'API REST di atrion: ogni richiesta e ogni connessione OAuth nel log dell'audit, con client, persona e risultato."
---

# Ricostruire le chiamate API

Vedere quali programmi hanno inviato quali richieste ad atrion tramite l'API REST e quando hanno ottenuto un token.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**. Nel log dell'audit vedono solo le chiamate tramite REST e MCP e le connessioni, non il resto dell'audit.

## Passaggi

1. Apri **Amministrazione di sistema › Interfacce › API**. In fondo alla **Panoramica** ci sono i pulsanti **Chiamate** e **Connessioni**.

    ![Apri Amministrazione di sistema › Interfacce › API](../../assets/screenshots/api-protokolle/01-uebersicht.png)

2. Fai clic su **Chiamate**. atrion apre il log dell'audit con le **Chiamate REST** degli ultimi 7 giorni: data e ora, indirizzo, risultato, persona e canale. Gli errori sono in rosso. Con il campo di ricerca restringi ulteriormente.

    ![Fai clic su Chiamate](../../assets/screenshots/api-protokolle/02-aufrufe.png)

3. Nella panoramica fai clic su **Connessioni**. L'elenco mostra gli ultimi 30 giorni: quando un programma ha ottenuto un token, quando un client è stato creato o modificato e quando una persona ha collegato o scollegato un'app.

    ![Fai clic su Connessioni](../../assets/screenshots/api-protokolle/03-verbindungen.png)

## Note

- Rimuovi il filtro **Ultimi 7 giorni** o **Ultimi 30 giorni** per vedere le voci più vecchie.
- Le chiamate di un singolo programma si aprono con il pulsante **Chiamate** in alto nel suo [client API](api-client-anlegen.md).
- I log non contengono token né contenuti delle richieste.
- Le chiamate degli assistenti IA si trovano in [Ricostruire le chiamate MCP](../../mcp/einrichten/mcp-protokolle.md).
- L'elenco fa parte dell'[audit](../../benutzer/administration/audit/aenderungen-nachvollziehen.md). Chi ha il diritto **Audit: Lettura** vi trova anche, in **Amministrazione di sistema › Monitoraggio › Audit › Log**, cosa hanno fatto le persone nell'interfaccia.
