---
description: "atrion API property_archive (POST /properties/{id}/archive): Archives a property."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_archive

`POST /api/atrion/v1/properties/{id}/archive`

Archives a property. It stays stored and can be restored; nothing is deleted.

| Property | Value |
|---|---|
| MCP tool | `property_archive` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `property.archive` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
