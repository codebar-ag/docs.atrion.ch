---
description: "atrion API rent_set_definitive (POST /rents/{id}/set_definitive): Sets a provisional rent as definitive."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_set_definitive

`POST /api/atrion/v1/rents/{id}/set_definitive`

Sets a provisional rent as definitive. Ancillary costs must be named one by one then; afterwards the rent changes only with a note why (rent.correct).

| Property | Value |
|---|---|
| MCP tool | `rent_set_definitive` |
| Right | atrion User |
| Type | writing |
| Operation | `rent.set_definitive` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
