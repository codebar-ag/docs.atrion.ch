---
description: "atrion API street_read (GET /streets/{id}): Reads one street of Swiss Post by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# street_read

`GET /api/atrion/v1/streets/{id}`

Reads one street of Swiss Post by its id with all fields the API shows.

| Property | Value |
|---|---|
| MCP tool | `street_read` |
| Right | atrion User |
| Type | reading |
| Operation | `street.read` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
