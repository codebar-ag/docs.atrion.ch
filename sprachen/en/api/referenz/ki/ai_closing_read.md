---
description: "atrion API ai_closing_read (GET /ai_closings/{id}): Reads one monthly receipt of the AI usage by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_closing_read

`GET /api/atrion/v1/ai_closings/{id}`

Reads one monthly receipt of the AI usage by its id with all fields the API shows.

| Property | Value |
|---|---|
| MCP tool | `ai_closing_read` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `ai_closing.read` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
