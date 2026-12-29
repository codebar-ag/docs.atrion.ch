---
description: "atrion API master_data_lists (POST /op/master_data.lists): Returns every master data list of atrion at once: per list its values with id, code, labels in …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_data_lists

`POST /api/atrion/v1/op/master_data.lists`

Returns every master data list of atrion at once: per list its values with id, code, labels in German, French, Italian and English, position and active flag. The importer checks its code mappings against it.

| Property | Value |
|---|---|
| MCP tool | `master_data_lists` |
| Right | atrion User |
| Type | reading |
| Operation | `master_data.lists` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
