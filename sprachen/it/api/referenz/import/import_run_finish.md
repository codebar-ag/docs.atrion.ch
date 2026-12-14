---
description: "atrion API import_run_finish (POST /import_runs/{id}/finish): Finishes a running import run and stores its report: counts per kind of data, no personal data."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_finish

`POST /api/atrion/v1/import_runs/{id}/finish`

Finishes a running import run and stores its report: counts per kind of data, no personal data. Only the user who started the run or atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `import_run_finish` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `import_run.finish` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id of the record. |
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `report` | oggetto | sì | Counts only, per kind of data: {"contact": {"source": 1916, "created": 1900, "skipped": 16}}. Names in snake_case, numbers at least 0; never values of records. |
