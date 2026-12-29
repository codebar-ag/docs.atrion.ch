---
description: "L'API REST di atrion: URL di base, autenticazione con OAuth 2.0, versioni, ricerca, esecuzione di prova, idempotenza, errori e limiti di richieste."
---

# Principi

Tramite l'API REST altri programmi leggono e scrivono in atrion, ad esempio una contabilità o l'importazione da un sistema precedente. Ogni funzione di atrion è un'**operazione**, che esiste anche come [strumento MCP](../mcp/werkzeuge/index.md).

<div class="atrion-karten" markdown>
[**Riferimento dell'API** Tutte le operazioni con percorso, diritto e campi di input.](referenz/index.md)
</div>

## URL di base e descrizione

Tutti i percorsi iniziano con `/api/atrion/v1` all'indirizzo della tua istanza atrion, ad esempio `https://kunde.atrion.ch/api/atrion/v1/mandates`.

Ogni istanza fornisce la descrizione leggibile dalle macchine (OpenAPI 3.1) sotto `/api/atrion/v1/openapi.json`, con un token di accesso come per ogni altra chiamata (vedi [Autenticazione](#autenticazione)). Senza un token valido atrion risponde con `401`. Puoi scaricare qui la versione descritta da questa documentazione: [openapi.json](openapi.json).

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

REST e MCP indicano ogni record con un UUID, per esempio `/mandates/3f2c6a1e-8b4d-4c5e-9a7f-1d2e3b4c5a6f`. Vale per contatti, indirizzi, comunicazioni, conti bancari, parti, appartenenze, relazioni, mandati, immobili, edifici, oggetti, team, membri dei team, utenti, società e i provider, gli utilizzi e i consumi di IA: nei percorsi, campi, riferimenti, filtri, risultati della chiamata cumulativa e `candidates` di un possibile duplicato. Un numero in quel punto viene rifiutato (`422`). I valori delle liste di dati di base, amministrazioni, paesi e registri svizzeri mantengono il loro numero.

Un record che non puoi vedere e uno che non esiste danno la stessa risposta. Un ID non rivela quindi né quanti record ci sono né quali esistono. L'interfaccia web continua a mostrare i numeri di Odoo nei suoi indirizzi.

## Cercare e sfogliare

Cerchi con `GET` sull'elenco, ad esempio `/mandates`:

- `filter[campo]=valore` filtra, con operatori come `filter[campo][ilike]=zürich`, `filter[date_start][>=]=2025-01-01` o `filter[state][in]=active,terminated`. Più filtri valgono insieme, anche sullo stesso campo. Ogni altro parametro può comparire una sola volta.
- `text` cerca liberamente nel nome, `sort=-date_start` ordina in modo decrescente.
- `limit` (al massimo 200) e `cursor` sfogliano: la risposta contiene `next_cursor` finché ci sono altre voci. Lo specchietto locativo, le scadenze, i documenti mancanti e i dati REA mancanti si sfogliano allo stesso modo e indicano anche il numero con `total`.

## Scrivere

- **Esecuzione di prova:** con `?dry_run=true` atrion verifica tutto e non salva nulla. La risposta `{valid, errors}` indica tutti gli errori in una volta. atrion non conserva mai un'esecuzione di prova per l'`Idempotency-Key`: ogni ripetizione verifica lo stato di oggi.
- **Motivo e nota:** quando un record non è più una bozza, i suoi campi chiave (per esempio numero, indirizzo o inizio di un immobile) cambiano solo con un motivo nel campo `reason` dell'operazione `update`. Ogni correzione dello storico (`correct`) richiede una nota nel campo `correction_note`. Entrambi compaiono poi nella cronologia e nell'audit.
- **Eliminare l'inserimento errato:** `POST /<elenco>/{id}/delete_mistake` rimuove ciò che è stato registrato per errore, finché nulla vi fa riferimento. Serve il ruolo **atrion Administrator**. Altrimenti non si elimina nulla, si archivia.
- **Idempotenza:** invia con `POST` e `PATCH` l'intestazione `Idempotency-Key`, da 1 a 128 caratteri, per esempio un UUID. Per 24 ore la stessa chiamata restituisce allora la risposta salvata (`Idempotent-Replayed: true`) e nulla viene creato due volte.
    - Altri input con la stessa chiave danno `409` ([idempotency-conflict](errors/idempotency-conflict.md)).
    - atrion salva le risposte riuscite e gli input che non corrispondono allo schema ([invalid-input](errors/invalid-input.md)). Non salva regole violate, conflitti, diritti mancanti e risposte con un segreto: la ripetizione successiva viene eseguita di nuovo. Anche ciò che legge soltanto, per esempio una ricerca, viene riletto ogni volta: vedi sempre ciò che puoi vedere adesso.
    - Se due chiamate con la stessa chiave arrivano insieme, la seconda aspetta e riceve la risposta della prima.
    - Se non puoi più vedere il record della risposta salvata, ricevi `404`; la chiamata non viene eseguita di nuovo.
- **Gruppo:** `POST /batch` esegue fino a 500 operazioni in una sola chiamata. Ogni voce torna come `{ref, status, id, output, problem}`: `output` è ciò che restituisce l'endpoint dell'operazione stessa, per esempio con gli ID degli edifici che un `property.create` ha creato insieme all'immobile. Ogni voce è indipendente: se una fallisce, le altre continuano.
- **Ripetere un gruppo:** una `Idempotency-Key` vale per tutto il gruppo. Se lo invii di nuovo con la stessa chiave, vengono rieseguite solo le voci fallite, quelle che leggono soltanto e quelle la cui risposta contiene un segreto. `Idempotent-Replayed: true` compare nella risposta se nessuna voce che modifica dati è stata eseguita di nuovo.
- **Esecuzione di prova per una voce:** se una voce porta `dry_run: true` nel suo input, atrion la verifica soltanto e risponde `200` con `{valid, errors}`. Non crea nulla, nessun `$ref` può indicarla e con `valid: false` conta come fallita.
- **Riferimenti in un gruppo:** una voce può fare riferimento a una voce precedente riuscita. `{"$ref": "<ref>"}` diventa il suo ID. `{"$ref": "<ref>", "pointer": "/buildings/0/id"}` diventa il valore a cui punta il JSON Pointer (RFC 6901, con `~0` e `~1`, indici senza zeri iniziali) nel suo `output`, per esempio un edificio creato insieme a un `property.create`: `{"ref": "u1", "operation": "unit.create", "input": {"property": {"$ref": "p1"}, "building": {"$ref": "p1", "pointer": "/buildings/0/id"}}}`. Funziona anche come esecuzione di prova. Se il puntatore non punta a nulla o non è un puntatore, la voce fallisce con `unresolved-reference`, come per un riferimento sconosciuto, e l'errore indica il campo. Gli edifici di un immobile compaiono nell'output nell'ordine in cui sono stati creati; dopo `property.create` è l'ordine dell'input.
- **Esecuzione di prova su più gruppi:** se suddividi un'esecuzione di prova (`dry_run`) su più gruppi, dai a ciascuno lo stesso `dry_run_session` (una chiave da 1 a 64 caratteri, solo insieme a `dry_run`). Un gruppo successivo rifiuta allora come `possible-duplicate` un contatto che uno precedente avrebbe creato, come farebbe l'esecuzione reale. atrion dimentica la sessione un giorno dopo il suo ultimo gruppo.
- **Dati da un sistema precedente:** ogni record aziendale ha i tre campi `import_source`, `import_internal_key` e `import_reference`. Solo atrion Administrator li imposta alla creazione e alla modifica; compaiono nell'output e si filtrano con `=` e `in`. Fonte e chiave interna insieme esistono una sola volta: creare un secondo record con la stessa chiave dà `409`. atrion non cerca mai da sé tramite questi campi; per modificare un record esistente, trovalo con il filtro e modificalo tramite il suo ID. Una voce di elenco (comunicazione, conto bancario) viene modificata solo se porta il suo `id`; senza `id` è nuova.
- **L'importatore di atrion** è un normale client API. Il suo utente ha bisogno del ruolo **atrion Administrator** per poter impostare le chiavi d'importazione, creare anche mandati conclusi e attivare, disdire e archiviare mandati. Crea soltanto e non modifica mai un record esistente. C'è una sola importazione per istanza; l'importatore la annuncia con `import_runs/start` e la chiude con `finish`. atrion ne rifiuta una seconda, e una interrotta non viene proseguita. Nessun client API diventa follower dei record che crea.

## Limiti dell'input

- Il corpo di una richiesta è di al massimo 64 MB, tramite MCP 1 MB. Oltre, atrion risponde `413` ([too-large](errors/too-large.md)).
- I numeri interi sono compresi tra -2147483647 e 2147483647. atrion non accetta `NaN` e `Infinity`.
- I limiti dei singoli campi sono nella descrizione OpenAPI come `maxLength` e `pattern`, per esempio per gli indirizzi: un NPA in Svizzera e nel Liechtenstein ha 4 cifre, altrove al massimo 10 lettere e cifre; via, complemento, località e c/o hanno al massimo 128 caratteri.
- Il JSON è annidato al massimo per 64 livelli. I testi non contengono il carattere NUL e solo caratteri Unicode completi.
- `HEAD` risponde come `GET`, senza corpo. Ogni metodo che un percorso non conosce dà `405`; l'intestazione `Allow` indica quelli ammessi.

## Errori

Gli errori arrivano come `application/problem+json` (RFC 9457) con `status`, `title`, `detail` e `instance` (il riferimento alla voce nell'audit). Con `422`, `errors[]` elenca ogni campo non valido con `field` e `text`. `text` è una frase intera che puoi mostrare. `title`, `detail` e `text` sono nella lingua della richiesta: invia per questo `Accept-Language`, per esempio `it-CH`. `type`, `status` e i nomi dei campi sono uguali in ogni lingua. Restano in inglese solo gli errori il cui testo è fissato da OAuth 2.0 e JSON-RPC (MCP).

| Stato | Significato |
|---|---|
| 400 | La richiesta è malformata, ad esempio non è JSON. |
| 401 | Nessun token, token non valido o scaduto. Un programma con client credentials ne ottiene allora uno nuovo. |
| 403 | L'utente o il client non può eseguire l'operazione. |
| 404 | L'operazione o il record non esiste o non è visibile. |
| 405 | Il percorso esiste, ma non con questo metodo, vedi `Allow`. |
| 409 | Conflitto, ad esempio una `Idempotency-Key` riutilizzata, un possibile duplicato o un record con la stessa chiave d'importazione. |
| 413 | Il corpo della richiesta è troppo grande. |
| 422 | Input o regola aziendale violati. Una regola aziendale arriva come `rule-violation` con tutti i motivi in `errors`, per esempio tutto ciò che impedisce di archiviare un contatto. |
| 429 | Troppe richieste, vedi `Retry-After`. |

Ogni tipo di errore ha una propria pagina con la causa e che cosa puoi fare: [Errori](errors/index.md). Il suo indirizzo è nel campo `type`.

## Domande all'IA

Un programma interroga il provider di IA tramite atrion, con `POST /ai/ask` ([ai_ask](referenz/ki/ai_ask.md)); non riceve mai una chiave del provider. Gli servono il ruolo **atrion Administrator** e un client che può scrivere. Se la risposta non arriva, il campo `reason` dell'errore ne indica il motivo:

| `reason` | Significato | Che cosa puoi fare |
|---|---|---|
| `too_large` | La domanda o la sua risposta è troppo lunga per il modello. | Chiedere meno in una volta. |
| `quota` | L'utilizzo ha esaurito le chiamate, i token o le pagine del giorno, oppure il credito presso il provider è esaurito. | Per il limite del giorno attendere il giorno dopo; `retry_after` indica i secondi fino a mezzanotte in Svizzera. Per un utilizzo con 0 chiamate al giorno `retry_after` manca: serve un limite più alto. Altrimenti ricaricare il credito presso il provider. |
| `busy` | Il provider ha troppo da fare. | Chiedere di nuovo più tardi; `retry_after` indica i secondi, se il provider li comunica. |
| `declined` | Il modello o il suo filtro dei contenuti rifiuta la domanda. | Modificare la domanda. |
| `unavailable` | Il provider non è raggiungibile, segnala un errore o rifiuta la chiave. | Chiedere di nuovo più tardi; se il problema rimane, controllare il provider in atrion. |

Se l'utilizzo non è pronto, ricevi [ai-not-configured](errors/ai-not-configured.md) e `reason` indica che cosa manca. I limiti del giorno si impostano nell'[utilizzo](../benutzer/administration/ki/atrion_ai.md).

## Limiti di richieste

Ogni risposta porta le intestazioni `RateLimit-Policy` e `RateLimit` con le richieste rimanenti e i secondi fino all'azzeramento. Se un limite viene superato, atrion risponde con `429` e `Retry-After`. Imposti i limiti in [Limiti di richieste](einrichten/rate-limits.md).

## Registro

Ogni chiamata compare nel log dell'audit, con client, operazione, durata e risultato, vedi [Ricostruire le chiamate API](einrichten/api-protokolle.md).
