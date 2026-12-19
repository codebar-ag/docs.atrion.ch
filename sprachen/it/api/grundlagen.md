---
description: "L'API REST di atrion: URL di base, autenticazione con OAuth 2.0, versioni, ricerca, prova a vuoto, idempotenza, errori e limiti di richieste."
---

# Principi

Tramite l'API REST altri programmi leggono e scrivono in atrion, ad esempio una contabilità o l'importazione da un sistema precedente. Ogni funzione di atrion è un'**operazione**, che esiste anche come [strumento MCP](../mcp/werkzeuge/index.md).

<div class="atrion-karten" markdown>
[**Riferimento dell'API** Tutte le operazioni con percorso, diritto e campi di input.](referenz/index.md)
</div>

## URL di base e descrizione

Tutti i percorsi iniziano con `/api/atrion/v1` all'indirizzo della tua istanza atrion, ad esempio `https://kunde.atrion.ch/api/atrion/v1/mandates`.

Ogni istanza fornisce la descrizione leggibile dalle macchine (OpenAPI 3.1) sotto `/api/atrion/v1/openapi.json`, senza autenticazione. Puoi scaricare qui la versione descritta da questa documentazione: [openapi.json](openapi.json).

## Autenticazione

atrion accetta solo token di accesso emessi dal proprio server OAuth 2.0. Ogni chiamata porta il token nell'intestazione:

```http
Authorization: Bearer <token>
```

atrion stesso è il server OAuth: `/atrion/oauth/authorize`, `/atrion/oauth/token`, `/atrion/oauth/revoke`, metadati sotto `/.well-known/oauth-authorization-server`. Un token per l'API REST ha l'ambito `atrion`, uno per MCP l'ambito `mcp`. Ci sono due modi per ottenere un token:

- **Client credentials** per programmi senza persona, per esempio un'interfaccia con la contabilità. Un amministratore crea il client API e genera il suo segreto del client, vedi [Creare un client API](einrichten/api-client-anlegen.md). Con esso il programma ottiene un token e ne ottiene uno nuovo quando scade:

    ```http
    POST /atrion/oauth/token
    Authorization: Basic base64(<client-id>:<client-secret>)
    Content-Type: application/x-www-form-urlencoded

    grant_type=client_credentials
    ```

    Il client stabilisce quali mandati e quali operazioni vede il token.
- **Authorization code con PKCE** per programmi che lavorano per conto di una persona. La persona accede ad atrion e dà il suo consenso. Il client lo crei sotto [Creare un client OAuth](../mcp/einrichten/oauth-client-anlegen.md).

Un token non vede mai più di quanto possano la persona o il client. Un'operazione per **atrion Administrator** funziona solo con un token il cui utente ha questo ruolo. atrion non accetta chiavi API fisse, nemmeno quelle che qualcuno ha generato a mano in Odoo. La descrizione OpenAPI indica entrambi i modi come `oauth2`.

## Versioni

Ogni operazione ha una versione. Senza indicazione vale la più recente. Con l'intestazione `atrion-Version: 1` fissi il tuo programma su una versione; la risposta indica la versione usata.

## ID

REST e MCP indicano ogni record con un UUID, per esempio `/mandates/3f2c6a1e-8b4d-4c5e-9a7f-1d2e3b4c5a6f`. Vale per contatti, indirizzi, comunicazioni, conti bancari, parti, appartenenze, mandati, team, utenti, società, esecuzioni di importazione e i fornitori, gli utilizzi e i consumi di IA: nei percorsi, campi, riferimenti, filtri, risultati della chiamata cumulativa, `candidates` di un possibile duplicato e nell'intestazione `atrion-Import-Run`. Un numero in quel punto viene rifiutato (`422`). I valori delle liste di dati di base, unità di gestione, paesi e registri svizzeri mantengono il loro numero.

Un record che non puoi vedere e uno che non esiste danno la stessa risposta. Un ID non rivela quindi né quanti record ci sono né quali esistono. L'interfaccia web continua a mostrare i numeri di Odoo nei suoi indirizzi; lì apri un'esecuzione di importazione con `/atrion/import_runs/<uuid>`.

## Cercare e sfogliare

Cerchi con `GET` sull'elenco, ad esempio `/mandates`:

- `filter[campo]=valore` filtra, con operatori come `filter[campo][ilike]=zürich`, `filter[date_start][>=]=2025-01-01` o `filter[state][in]=active,terminated`.
- `text` cerca liberamente nel nome, `sort=-date_start` ordina in modo decrescente.
- `limit` (al massimo 200) e `cursor` sfogliano: la risposta contiene `next_cursor` finché ci sono altre voci.

## Scrivere

- **Prova a vuoto:** con `?dry_run=true` atrion verifica tutto e non salva nulla. La risposta `{valid, errors}` indica tutti gli errori in una volta.
- **Idempotenza:** con l'intestazione `Idempotency-Key`, la stessa chiamata entro 24 ore restituisce la risposta salvata (`Idempotent-Replayed: true`). La stessa chiave con altri input dà `409`.
- **Gruppo:** `POST /batch` esegue fino a 500 operazioni in una sola chiamata. Se un'operazione crea altri record, per esempio gli edifici di un immobile, il suo risultato indica i loro ID per chiave d'importazione sotto `nested`.
- **Importazione:** un'esecuzione di importazione (`import_run_start`) raggruppa tutte le scritture con l'intestazione `atrion-Import-Run`; `import_run_revert` la annulla. Le esecuzioni di importazione e le chiavi di importazione sono riservate ad atrion Administrator. L'importatore è un normale client API: il suo utente ha bisogno del ruolo **atrion Administrator**, così da poter anche creare mandati conclusi e attivare, disdire e archiviare mandati.

## Errori

Gli errori arrivano come `application/problem+json` (RFC 9457) con `status`, `title`, `detail` e `instance` (il riferimento alla voce nell'audit). Con `422`, `errors[]` elenca ogni campo non valido con `field` e `text`.

| Stato | Significato |
|---|---|
| 400 | La richiesta è malformata, ad esempio non è JSON. |
| 401 | Nessun token, token non valido o scaduto. Un programma con client credentials ne ottiene allora uno nuovo. |
| 403 | L'utente o il client non può eseguire l'operazione. |
| 404 | L'operazione o il record non esiste o non è visibile. |
| 409 | Conflitto, ad esempio una `Idempotency-Key` riutilizzata. |
| 422 | Input o regola aziendale violati. |
| 429 | Troppe richieste, vedi `Retry-After`. |

## Limiti di richieste

Ogni risposta porta le intestazioni `RateLimit-Policy` e `RateLimit` con le richieste rimanenti e i secondi fino all'azzeramento. Se un limite viene superato, atrion risponde con `429` e `Retry-After`. Imposti i limiti in [Limiti di richieste](einrichten/rate-limits.md).

## Registro

Ogni chiamata compare nel log dell'audit, con client, operazione, durata e risultato, vedi [Ricostruire le chiamate API](einrichten/api-protokolle.md).
