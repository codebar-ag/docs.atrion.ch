---
description: "Ricostruire le chiamate MCP in atrion: quale assistente IA ha avuto accesso ad atrion per quale persona, nel log dell'audit con il risultato."
---

# Ricostruire le chiamate MCP

Vedere quali assistenti IA hanno avuto accesso ad atrion tramite MCP, per chi e con quale risultato.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**. Nel log dell'audit vedono solo le chiamate tramite REST e MCP e le connessioni, non il resto dell'audit.

## Passaggi

1. Apri l'app **MCP**. In fondo alla **Panoramica** ci sono i pulsanti **Chiamate** e **Connessioni**.

    ![Apri l'app MCP](../../assets/screenshots/mcp-protokolle/01-uebersicht.png)

2. Fai clic su **Chiamate**. atrion apre il log dell'audit con le **Chiamate MCP** degli ultimi 7 giorni: data e ora, operazione, risultato, persona e canale. Gli errori sono in rosso. Con il campo di ricerca restringi ulteriormente.

    ![Fai clic su Chiamate](../../assets/screenshots/mcp-protokolle/02-aufrufe.png)

## Note

- Rimuovi il filtro **Ultimi 7 giorni** per vedere le chiamate più vecchie.
- **Connessioni** mostra quando un assistente ha effettuato l'accesso, quando una persona ha collegato o scollegato un'app e quando un programma ha ottenuto un token.
- Quale strumento ha usato una chiamata lo vedi nella colonna **Testo** come nome dell'operazione: `mandate.search` per lo strumento `mandate_search`. Le richieste senza operazione figurano con il loro metodo MCP, per esempio `tools/list`. Quale assistente ha effettuato la chiamata lo vedi nella colonna **Client**, che aggiungi con l'icona a destra dell'intestazione dell'elenco.
- I log non contengono token né contenuti delle chiamate.
- Un'esecuzione di prova e una chiamata non riuscita non lasciano eventi aziendali, perché non è stato salvato nulla. La chiamata stessa è nell'elenco, un'esecuzione di prova con l'aggiunta «(esecuzione di prova)». Con i filtri **Esecuzione di prova** e **Senza esecuzioni di prova** mostri solo queste o le nascondi.
- Se una modifica a un client OAuth o a un'app collegata non può essere registrata, atrion la rifiuta.
- Le voci non vengono mai eliminate.
- Un clic su una riga apre la chiamata. Ciò che ha modificato e letto, e cos'altro è successo nella stessa sessione, atrion lo mostra solo a chi ha il diritto **Audit: Lettura**.
