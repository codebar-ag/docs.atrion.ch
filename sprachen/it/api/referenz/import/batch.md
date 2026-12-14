---
description: "atrion API batch (POST /batch): Run up to 500 operations"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# batch

`POST /api/atrion/v1/batch`

The entries run in order, each in its own savepoint: a failed entry does not stop the others. One result per entry. A rate limit counts the batch once.

| Proprietà | Valore |
|---|---|
| Strumento MCP | solo REST |
| Diritto | secondo l'operazione |
| Tipo | – |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `entries` | Elenco di object | sì |  |
| `import_run` | integer |  | Id of a running import run: every entry belongs to it. Same as header atrion-Import-Run. |
