---
description: "atrion API ai_use_update (PATCH /ai_uses/{id}): Changes fields of an AI use."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_use_update

`PATCH /api/atrion/v1/ai_uses/{id}`

Changes fields of an AI use. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | REST only |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai_use.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean |  | On |
| `daily_limit` | integer |  | How often a day atrion asks the provider at most, for clients (ai.ask) and for itself. A day is one in Switzerland. |
| `daily_pages` | integer |  | After so many pages a provider read atrion sends no more that day; 0: no limit. |
| `daily_tokens` | integer |  | After so many tokens of questions and answers atrion asks no more that day; 0: no limit. |
| `model` | string |  | Own model of the use; empty: the model of the provider. |
| `provider` | Value: id or code |  | Provider |
| `sequence` | integer |  | Place in the list of the uses. |
