---
modul: atrion_api
version: 20.0.2.0.0
quelle: 04a4eee
description: "L'app atrion API: collegare in modo sicuro ad atrion programmi tramite REST e assistenti di IA come Claude o ChatGPT tramite MCP."
---

# atrion API

Collega ad atrion altri programmi tramite REST e assistenti di IA come Claude, ChatGPT o Copilot Studio tramite MCP.

## Scopo

Ogni funzione di atrion è disponibile anche come interfaccia: per una contabilità, un'importazione da un sistema precedente o un assistente di IA che cerca mandati o crea contatti per tuo conto. Decidi tu chi ha accesso, cosa vede e quante richieste può fare, e vedi ogni richiesta nel log dell'audit.

| Via | Per chi |
|---|---|
| **Client API** con ID client e segreto del client | Programmi che lavorano da soli, ad esempio un'esportazione notturna o un'importazione. Con essi il programma ottiene da sé un token (OAuth 2.0, client credentials). |
| **App collegata** | App come Claude o ChatGPT che una persona collega con il proprio accesso e che lavorano con i suoi diritti (OAuth 2.0 con accesso) |

Entrambe le vie passano da OAuth 2.0. Per REST e MCP atrion non accetta chiavi fisse che non scadono mai.

## Installazione

Cerca *atrion API* sotto **App** e installala. Dipende da [atrion](../benutzer/verwaltung/atrion.md). È il passo 4 della configurazione. Poi sotto **Amministrazione di sistema › Interfacce** si trovano gli ambiti **API** e **MCP**. Entrambi sono strutturati allo stesso modo: **Panoramica** con i pulsanti **Chiamate** e **Connessioni**, i client, **App collegate**, ciò che è disponibile (**Endpoint API** o **Strumenti MCP**), **Impostazioni** e **Limiti di richieste**. Le chiamate e le connessioni sono nel log dell'audit; i pulsanti lo aprono già filtrato.

## Funzioni

| Funzione | Dove |
|---|---|
| [Creare un client API](einrichten/api-client-anlegen.md) | **Amministrazione di sistema › Interfacce › API › Client API** |
| Consultare gli endpoint API | **Amministrazione di sistema › Interfacce › API › Endpoint API** |
| [Limiti di richieste](einrichten/rate-limits.md) | **Amministrazione di sistema › Interfacce › API › Limiti di richieste** e **Amministrazione di sistema › Interfacce › MCP › Limiti di richieste** |
| [Ricostruire le chiamate API](einrichten/api-protokolle.md) | Pulsanti **Chiamate** e **Connessioni** su **Amministrazione di sistema › Interfacce › API › Panoramica**, **Chiamate** nel client API |
| [Impostazioni dell'API](einrichten/api-einstellungen.md) | **Amministrazione di sistema › Interfacce › API › Impostazioni** |
| [Collegare Claude ad atrion](../mcp/einrichten/claude-verbinden.md) | in Claude: **Impostazioni › Connettori** |
| [Impostazioni MCP](../mcp/einrichten/mcp-einstellungen.md) | **Amministrazione di sistema › Interfacce › MCP › Impostazioni** |
| [Creare un client OAuth](../mcp/einrichten/oauth-client-anlegen.md) | **Amministrazione di sistema › Interfacce › MCP › Client OAuth** |
| [Collegare il tuo programma tramite MCP](../mcp/einrichten/mcp-schluessel.md) | **Amministrazione di sistema › Interfacce › API › Client API** |
| [App collegate](../mcp/einrichten/verbundene-apps.md) | **Amministrazione di sistema › Interfacce › MCP › App collegate** e **Amministrazione di sistema › Interfacce › API › App collegate** |
| [Strumenti MCP](../mcp/einrichten/mcp-werkzeuge.md) | **Amministrazione di sistema › Interfacce › MCP › Strumenti MCP** |
| [Ricostruire le chiamate MCP](../mcp/einrichten/mcp-protokolle.md) | Pulsanti **Chiamate** e **Connessioni** su **Amministrazione di sistema › Interfacce › MCP › Panoramica** |

I dettagli tecnici sono nella [documentazione dell'API](grundlagen.md) e nella [documentazione MCP](../mcp/mcp-server.md).

**Importazione da un sistema precedente.** L'importatore di atrion riprende i dati da un sistema precedente tramite un normale client API. Può fare ciò che può fare l'utente del client: con il ruolo **atrion Administrator** crea amministrazioni e team, annota per ogni record la sua provenienza e riprende i mandati nel loro stato precedente (creare mandati già conclusi, attivarli, disdirli e archiviarli). Una prova a vuoto dell'importatore compare nell'audit come un unico evento, non come migliaia di modifiche. Ciò che l'importatore ha creato resta come ogni altro record: annullare un'intera esecuzione in una volta o eliminare tutti i dati non è possibile tramite l'interfaccia.

## Impostazioni

Sotto **Amministrazione di sistema › Interfacce › API › Impostazioni** (API REST):

| Impostazione | Significato |
|---|---|
| OpenAPI | La descrizione dell'interfaccia REST |
| Token per client credentials | Per quanto tempo vale il token di un programma |
| Limiti di richieste | Porta all'elenco dei limiti, anche sotto **Amministrazione di sistema › Interfacce › API › Limiti di richieste** |

Sotto **Amministrazione di sistema › Interfacce › MCP › Impostazioni**:

| Impostazione | Significato |
|---|---|
| Indirizzo MCP | L'indirizzo che inserisci come connettore in Claude, ChatGPT o Copilot Studio |
| Consenso, Consenso più lungo | Per quanto tempo un'app collegata può lavorare senza un nuovo consenso |
| Token di accesso | Per quanto tempo vale un token; l'app lo rinnova da sé |

## Diritti

Solo **atrion Administrator** vede gli ambiti **API** e **MCP**. Un client API vede solo i mandati che gli rilasci e, con **Sola lettura**, non può modificare nulla. Un'app collegata lavora con i diritti della persona che l'ha collegata. atrion mostra un segreto del client una sola volta e lo salva solo cifrato. Un nuovo segreto sostituisce subito quello vecchio. Chi disattiva un client elimina tutti i suoi token.

**atrion Administrator** vede nel log dell'audit le chiamate tramite REST e MCP e le connessioni, anche senza i diritti dell'[audit](../benutzer/administration/audit/audit_trail.md); il resto dell'audit lo vede solo chi ha **Audit: Lettura**.
