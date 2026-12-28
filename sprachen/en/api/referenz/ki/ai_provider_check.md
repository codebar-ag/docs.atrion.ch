---
description: "atrion API ai_provider_check (POST /ai_providers/{id}/check): Asks the AI provider for its models (GET <url>/models) and stores status, time and models."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_check

`POST /api/atrion/v1/ai_providers/{id}/check`

Asks the AI provider for its models (GET <url>/models) and stores status, time and models. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `ai_provider_check` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai_provider.check` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
