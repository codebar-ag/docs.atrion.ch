---
description: "atrion API master_data_lists (POST /op/master_data.lists): Returns every master data list of atrion at once: per list its values with id, code, labels in …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_data_lists

`POST /api/atrion/v1/op/master_data.lists`

Returns every master data list of atrion at once: per list its values with id, code, labels in German, French, Italian and English, position and active flag. The importer checks its code mappings against it.

| Propriété | Valeur |
|---|---|
| Outil MCP | `master_data_lists` |
| Droit | atrion User |
| Type | lecture |
| Opération | `master_data.lists` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | en-tête |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
