---
description: "atrion API price_index_read (GET /price_indexes/{id}): Reads one consumer price index (LIK) by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_read

`GET /api/atrion/v1/price_indexes/{id}`

Reads one consumer price index (LIK) by its id with all fields the API shows.

| Property | Value |
|---|---|
| MCP tool | `price_index_read` |
| Right | atrion User |
| Type | reading |
| Operation | `price_index.read` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
