---
description: "Il server MCP di atrion: collegare assistenti di IA come Claude ad atrion, autenticazione tramite OAuth 2.0, strumenti e sicurezza."
---

# Server MCP

Tramite il Model Context Protocol (MCP) un assistente di IA come Claude lavora direttamente con atrion: cercare mandati, creare contatti, assegnare membri a parti. Vede e può fare esattamente ciò che può la persona che ha effettuato l'accesso.

<div class="atrion-karten" markdown>
[**Strumenti MCP** Tutti gli strumenti con ambito, tipo e diritto.](werkzeuge/index.md)
[**Collegare a Claude** Aggiungere atrion come connettore in Claude.](einrichten/claude-verbinden.md)
</div>

## Indirizzo

Il server MCP funziona sotto `/atrion/mcp` all'indirizzo della tua istanza, ad esempio `https://kunde.atrion.ch/atrion/mcp`. Parla Streamable HTTP senza sessioni: ogni messaggio è un `POST` JSON-RPC. Parla una sola versione del protocollo, `2026-07-28`: ogni richiesta la indica in `params._meta` e nell'intestazione `MCP-Protocol-Version`. Un client più vecchio che inizia con `initialize` riceve `400` e il nome di questa versione.

## Autenticazione

atrion accetta solo token del proprio server OAuth 2.0, con l'ambito `mcp`.

- **Con l'accesso di una persona:** un assistente come Claude accede da sé. Trova il server tramite `/.well-known/oauth-protected-resource/atrion/mcp`, si registra se serve e manda la persona ad accedere ad atrion. Lì conferma per quanto tempo deve durare l'accesso. Gli accessi concessi sono elencati in [App collegate](einrichten/verbundene-apps.md) e lì si possono revocare.
- **Programmi propri senza persona:** un amministratore genera un segreto del client sul client API. Con esso il programma ottiene tramite client credentials un token con ambito `mcp` e lo invia come `Authorization: Bearer <token>`, vedi [Collegare il tuo programma tramite MCP](einrichten/mcp-schluessel.md).

Senza token o con un token errato il server risponde con `401` e un'indicazione `WWW-Authenticate` che rimanda all'accesso.

## Strumenti

Ogni [operazione dell'API](../api/referenz/index.md) è uno strumento con lo stesso nome e gli stessi campi di input, ad esempio `mandate_search` o `membership_create`. Poche esistono solo tramite REST: la chiamata cumulativa (`batch`), tutto ciò che modifica i provider di IA, i loro modelli e i loro utilizzi, e gli elenchi fissi dei dati di base. `tools/list` mostra solo ciò che la persona può fare; un client «sola lettura» vede solo gli strumenti di lettura. Gli strumenti di scrittura conoscono `dry_run` per verificare prima soltanto. Dove un motivo (`reason`) o una nota (`note`) è obbligatorio, lo strumento lo richiede come l'interfaccia web, vedi [Scrivere](../api/grundlagen.md#scrivere). Le ricerche restituiscono 50 voci per pagina con un cursore per la successiva.

## Conoscenza di atrion

Il server MCP contiene questa documentazione, affinché un assistente capisca atrion prima di agire: che cosa sono i mandati, le parti e i contatti, quali regole valgono (per esempio, ogni parte ha sempre almeno un membro) e chi può fare che cosa.

- Già alla connessione l'assistente riceve una panoramica di concetti, regole, ruoli e modo di lavorare.
- Con gli strumenti `docs_search` e `docs_read` cerca e legge ogni pagina di questa documentazione, nella lingua della persona connessa (tedesco, inglese, francese o italiano).
- Ogni strumento indica la pagina che lo spiega.
- Le pagine sono disponibili anche come risorse MCP `atrion://docs/<lingua>/<percorso>`.

La documentazione fa parte di atrion stesso; il server non ha bisogno di accesso a Internet.

## Sicurezza

- Le richieste dal browser devono provenire da un indirizzo consentito (intestazione `Origin`). L'esercizio inserisce altri indirizzi, separati da virgole, nel parametro di sistema `atrion_api.mcp_allowed_origins`.
- Ogni chiamata a uno strumento compare nel log dell'audit, con persona, client, strumento e risultato, vedi [Ricostruire le chiamate MCP](einrichten/mcp-protokolle.md).
- I limiti di richieste valgono come per l'API REST.
