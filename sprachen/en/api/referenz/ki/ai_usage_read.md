---
description: "atrion API ai_usage_read (GET /ai_usages/{id}): Reads one AI token usage by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_read

`GET /api/atrion/v1/ai_usages/{id}`

Reads one AI token usage by its id with all fields the API shows.

| Property | Value |
|---|---|
| MCP tool | `ai_usage_read` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `ai_usage.read` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
