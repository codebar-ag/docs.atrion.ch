---
description: "Il server MCP di atrion: collegare assistenti di IA come Claude ad atrion, autenticazione tramite OAuth o chiave MCP, strumenti e sicurezza."
---

# Server MCP

Tramite il Model Context Protocol (MCP) un assistente di IA come Claude lavora direttamente con atrion: cercare mandati, creare contatti, assegnare membri a parti. Vede e può fare esattamente ciò che può la persona che ha effettuato l'accesso.

<div class="atrion-karten" markdown>
[**Strumenti MCP** Tutti gli strumenti con ambito, tipo e diritto.](werkzeuge/index.md)
[**Collegare a Claude** Aggiungere atrion come connettore in Claude.](einrichten/claude-verbinden.md)
</div>

## Indirizzo

Il server MCP funziona sotto `/atrion/mcp` all'indirizzo della tua istanza, ad esempio `https://kunde.atrion.ch/atrion/mcp`. Parla Streamable HTTP senza sessioni: ogni messaggio è un `POST` JSON-RPC.

## Autenticazione

- **OAuth (consigliato):** un assistente come Claude accede da sé. Trova il server tramite `/.well-known/oauth-protected-resource/atrion/mcp`, si registra se serve e manda la persona ad accedere ad atrion. Lì conferma per quanto tempo deve durare l'accesso. Gli accessi concessi sono elencati in [App collegate](einrichten/verbundene-apps.md) e lì si possono revocare.
- **Chiave MCP:** per i tuoi programmi un amministratore genera sul client API una chiave con ambito `mcp` e la invia come `Authorization: Bearer <chiave>`, vedi [Generare una chiave MCP](einrichten/mcp-schluessel.md).

Senza chiave o con una chiave errata il server risponde con `401` e un'indicazione `WWW-Authenticate` che rimanda all'accesso.

## Strumenti

Ogni [operazione dell'API](../api/referenz/index.md) è uno strumento con lo stesso nome e gli stessi campi di input, ad esempio `mandate_search` o `membership_create`. `tools/list` mostra solo ciò che la persona può fare; una chiave «sola lettura» mostra solo gli strumenti di lettura. Gli strumenti di scrittura conoscono `dry_run` per verificare prima soltanto. Le ricerche restituiscono 50 voci per pagina con un cursore per la successiva.

## Conoscenza di atrion

Il server MCP contiene questa documentazione, affinché un assistente capisca atrion prima di agire: che cosa sono i mandati, le parti e i contatti, quali regole valgono (per esempio, una comunità ha sempre almeno due membri) e chi può fare che cosa.

- Già alla connessione l'assistente riceve una panoramica di concetti, regole, ruoli e modo di lavorare.
- Con gli strumenti `docs_search` e `docs_read` cerca e legge ogni pagina di questa documentazione, nella lingua della persona connessa (tedesco, inglese, francese o italiano).
- Ogni strumento indica la pagina che lo spiega.
- Le pagine sono disponibili anche come risorse MCP `atrion://docs/<lingua>/<percorso>`.

La documentazione fa parte di atrion stesso; il server non ha bisogno di accesso a Internet.

## Sicurezza

- Le richieste dal browser devono provenire da un indirizzo consentito (intestazione `Origin`). L'esercizio inserisce altri indirizzi, separati da virgole, nel parametro di sistema `atrion_api.mcp_allowed_origins`.
- Ogni chiamata a uno strumento compare nel [log MCP](einrichten/mcp-protokolle.md) e nell'audit, con persona, client, strumento e risultato.
- I limiti di richieste valgono come per l'API REST.
