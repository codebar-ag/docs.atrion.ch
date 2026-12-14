---
description: "atrion API master_region_update (PATCH /master_regions/{id}): Changes fields of a region."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_region_update

`PATCH /api/atrion/v1/master_regions/{id}`

Changes fields of a region. Fields left out stay as they are.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_region_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_region.update` Version 1 |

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
