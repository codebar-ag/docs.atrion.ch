---
description: "atrion API master_region_archive (POST /master_regions/{id}/archive): Archives a region."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_region_archive

`POST /api/atrion/v1/master_regions/{id}/archive`

Archives a region. It stays stored and can be restored; nothing is deleted.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_region_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_region.archive` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
