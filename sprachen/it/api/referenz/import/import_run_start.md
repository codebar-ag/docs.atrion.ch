---
description: "atrion API import_run_start (POST /op/import_run.start): Starts a run of the atrion importer and returns its id."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_start

`POST /api/atrion/v1/op/import_run.start`

Starts a run of the atrion importer and returns its id. Send it with every batch of the run: the audit notes it on every write and import_run.revert finds the records it created. Only an API client with the import right or atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `import_run_start` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `import_run.start` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `source` | string: `rimo_r5`, `immotop2`, `other` | sì | Legacy system the data comes from. |
| `kind` | string: `dry_run`, `import` | sì | dry_run when the batches are sent with dry_run, import when they are saved. |
