---
description: "Tutti i tipi di errore dell'API REST di atrion con lo stato HTTP, la causa e che cosa può fare il tuo programma."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Errori

Ogni errore dell'API REST indica nel campo `type` l'indirizzo di una di queste pagine. Il tuo programma distingue gli errori meglio con `type`, non con il testo.

Gli errori arrivano come `application/problem+json` (RFC 9457). `instance` è il numero della richiesta: porta alla voce nell'audit. Gli strumenti MCP segnalano gli stessi tipi.

| Tipo | Stato | Significato |
|---|---|---|
| [`bad-request`](bad-request.md) | 400 | Il corpo della richiesta non è JSON valido. |
| [`unauthorized`](unauthorized.md) | 401 | Il token di accesso manca, non è valido o è scaduto. |
| [`forbidden`](forbidden.md) | 403 | L'utente o il client non può eseguire questa operazione. |
| [`insufficient-scope`](insufficient-scope.md) | 403 | Il token è valido, ma non per questa interfaccia. |
| [`not-found`](not-found.md) | 404 | Il record non esiste, oppure non hai il diritto di vederlo. |
| [`unknown-operation`](unknown-operation.md) | 404 | Questo percorso, questa operazione o questa versione non esiste. |
| [`method-not-allowed`](method-not-allowed.md) | 405 | Il percorso esiste, ma non con questo metodo HTTP. |
| [`conflict`](conflict.md) | 409 | La richiesta contraddice un record che esiste già. |
| [`idempotency-conflict`](idempotency-conflict.md) | 409 | Lo stesso `Idempotency-Key` è già arrivato con un altro input. |
| [`possible-duplicate`](possible-duplicate.md) | 409 | Esiste già un contatto o una parte che potrebbe essere la stessa. |
| [`ai-not-configured`](ai-not-configured.md) | 409 | L'utilizzo dell'IA non è pronto in atrion. |
| [`too-large`](too-large.md) | 413 | Il corpo della richiesta è più grande di quanto il server accetti. |
| [`invalid-input`](invalid-input.md) | 422 | Uno o più campi non corrispondono allo schema dell'operazione. |
| [`rule-violation`](rule-violation.md) | 422 | L'input è scritto correttamente, ma una regola di atrion non lo consente. |
| [`unresolved-reference`](unresolved-reference.md) | 422 | Un `$ref` nella chiamata cumulativa non punta a nulla. |
| [`rate-limited`](rate-limited.md) | 429 | È stato raggiunto un limite di richieste in un periodo. |
| [`internal`](internal.md) | 500 | In atrion è successo qualcosa di inatteso. |
| [`ai-unavailable`](ai-unavailable.md) | 502 | Il provider di IA è configurato, ma al momento non risponde. |
| [`ai-no-answer`](ai-no-answer.md) | 502 | Il provider di IA ha risposto, ma la risposta non è utilizzabile. |
