---
description: "atrion API management_unit_update (PATCH /management_units/{id}): Changes fields of a management unit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_update

`PATCH /api/atrion/v1/management_units/{id}`

Changes fields of a management unit. Fields left out stay as they are.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `management_unit_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `management_unit.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | Abfrage |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `code` | string |  | Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `name` | string |  | Name |
| `sequence` | integer |  | Sequence |
| `address_contact` | Wert: Id oder Code |  | Address and sender of letters from this unit. |
| `users` | Liste von Wert: Id oder Code |  | atrion Users who see the mandates of this management unit. |
| `teams` | Liste von Wert: Id oder Code |  | The teams that work for this management unit. |
