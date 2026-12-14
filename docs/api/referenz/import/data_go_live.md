---
description: "atrion API data_go_live (POST /op/data.go_live): Ends the takeover of the legacy data: once and irreversibly."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_go_live

`POST /api/atrion/v1/op/data.go_live`

Ends the takeover of the legacy data: once and irreversibly. Afterwards data.reset and import_run.revert refuse. Only atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `data_go_live` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `data.go_live` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `database` | string | ja | Name of the database, as a confirmation that the right atrion is meant. |
