---
description: "atrion API import_run_finish (POST /import_runs/{id}/finish): Finishes a running import run and stores its report: counts per kind of data, no personal data."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_finish

`POST /api/atrion/v1/import_runs/{id}/finish`

Finishes a running import run and stores its report: counts per kind of data, no personal data. Only the user who started the run or atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `import_run_finish` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `import_run.finish` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `report` | Objekt | ja | Counts only, per kind of data: {"contact": {"source": 1916, "created": 1900, "skipped": 16}}. Names in snake_case, numbers at least 0; never values of records. |
