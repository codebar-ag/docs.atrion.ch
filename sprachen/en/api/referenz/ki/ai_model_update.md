---
description: "atrion API ai_model_update (PATCH /ai_models/{id}): Changes fields of an AI model."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_model_update

`PATCH /api/atrion/v1/ai_models/{id}`

Changes fields of an AI model. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `ai_model_update` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai_model.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `category` | string: `chat`, `embedding`, `speech`, `transcription`, `image`, `ocr`, `other` |  | What the model is for; told from its name unless somebody corrects it. |
| `reasoning` | string: `yes`, `no` |  | Whether the model takes a reasoning effort; null: told from the name. |
| `token_parameter` | string: `max_tokens`, `max_completion_tokens` |  | What the interface calls the limit of the answer; null: told from the name. |
| `web_search` | string: `yes`, `no` |  | Whether the model searches the internet; null: told from the name. |
