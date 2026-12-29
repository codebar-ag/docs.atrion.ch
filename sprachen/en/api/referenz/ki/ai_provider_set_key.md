---
description: "atrion API ai_provider_set_key (POST /ai_providers/{id}/set_key): Sets or replaces the key of an AI provider and checks the provider right away."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_set_key

`POST /api/atrion/v1/ai_providers/{id}/set_key`

Sets or replaces the key of an AI provider and checks the provider right away. The key is stored encrypted and never shown again. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `ai_provider_set_key` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai_provider.set_key` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `api_key` | string | yes | Key of the provider; stored encrypted, never shown again. |
