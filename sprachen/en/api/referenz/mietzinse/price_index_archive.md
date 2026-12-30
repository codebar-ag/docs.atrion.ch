---
description: "atrion API price_index_archive (POST /price_indexes/{id}/archive): Archives a consumer price index (LIK)."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_archive

`POST /api/atrion/v1/price_indexes/{id}/archive`

Archives a consumer price index (LIK). It stays stored and can be restored in atrion; nothing is deleted.

| Property | Value |
|---|---|
| MCP tool | `price_index_archive` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `price_index.archive` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
