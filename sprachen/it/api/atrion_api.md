---
modul: atrion_api
version: 20.0.1.0.0
quelle: 2181594
description: "L'app atrion API: collegare in modo sicuro ad atrion programmi tramite REST e assistenti di IA come Claude o ChatGPT tramite MCP."
---

# atrion API

Collega ad atrion altri programmi tramite REST e assistenti di IA come Claude, ChatGPT o Copilot Studio tramite MCP.

## Scopo

Ogni funzione di atrion esiste anche come interfaccia: per una contabilità, un'importazione da un sistema precedente o un assistente di IA che cerca mandati o crea contatti per te. Decidi tu chi ha accesso, cosa vede e quante richieste può fare, e vedi ogni richiesta nel registro.

| Via | Per chi |
|---|---|
| **Client API** con chiave | Programmi che lavorano da soli, ad esempio un'esportazione notturna o un'importazione |
| **OAuth** | App come Claude o ChatGPT che una persona collega con il proprio accesso e che lavorano con i diritti di questa persona |

## Installazione

Cerca *atrion API* sotto **Applicazioni** e installala. Dipende da [atrion](../benutzer/verwaltung/atrion.md). È il passaggio 4 dell'[installazione](../installation/index.md). Poi le app **API** e **MCP** compaiono sulla pagina iniziale.

## Funzioni

| Funzione | Dove |
|---|---|
| [Creare un client API](einrichten/api-client-anlegen.md) | **API › Client API** |
| [Limiti di richieste](einrichten/rate-limits.md) | **API › Limiti di richieste** |
| [Ricostruire le richieste REST](einrichten/api-protokolle.md) | **API › Log › Richieste REST** |
| [Impostazioni dell'API](einrichten/api-einstellungen.md) | **API › Impostazioni** |
| [Collegare Claude ad atrion](../mcp/einrichten/claude-verbinden.md) | in Claude: **Impostazioni › Connettori** |
| [Impostazioni MCP](../mcp/einrichten/mcp-einstellungen.md) | **MCP › Impostazioni** |
| [Creare un client OAuth](../mcp/einrichten/oauth-client-anlegen.md) | **MCP › Client OAuth** |
| [Generare una chiave MCP](../mcp/einrichten/mcp-schluessel.md) | **API › Client API** |
| [App collegate](../mcp/einrichten/verbundene-apps.md) | **MCP › App collegate** |
| [Strumenti MCP](../mcp/einrichten/mcp-werkzeuge.md) | **MCP › Strumenti MCP** |
| [Ricostruire le chiamate MCP](../mcp/einrichten/mcp-protokolle.md) | **MCP › Log › Chiamate MCP** |

I dettagli tecnici si trovano nella [documentazione dell'API](grundlagen.md) e nella [documentazione MCP](../mcp/mcp-server.md).

**Importazione da un sistema precedente.** Un client API con la casella **Importazione** selezionata riprende i dati da un sistema precedente. Può riprendere i mandati nel loro stato precedente: creare direttamente come disdetto un mandato già concluso, e attivare, disdire e archiviare mandati. Funziona solo tramite il canale di importazione e solo per un client di importazione attivo, mai tramite l'interfaccia normale o l'interfaccia utente.

## Impostazioni

Sotto **API › Impostazioni** (API REST):

| Impostazione | Significato |
|---|---|
| OpenAPI | La descrizione dell'interfaccia REST |
| Token per client credentials | Per quanto tempo è valido il token di un programma |
| Limiti di richieste | Porta all'elenco dei limiti |

Sotto **MCP › Impostazioni**:

| Impostazione | Significato |
|---|---|
| Indirizzo MCP | L'indirizzo che inserisci come connettore in Claude, ChatGPT o Copilot Studio |
| Consenso, Consenso più lungo | Per quanto tempo un'app collegata può lavorare senza un nuovo consenso |
| Token di accesso | Per quanto tempo è valido un token; l'app lo rinnova da sé |

## Diritti

Solo **atrion Administrator** vede le app **API** e **MCP**. Un client API vede solo i mandati che gli rilasci e, con **Sola lettura**, non può modificare nulla. Un'app collegata lavora con i diritti della persona che l'ha collegata. atrion mostra chiavi e segreti una sola volta e li salva solo cifrati.
