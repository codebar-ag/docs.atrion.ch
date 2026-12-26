---
description: "atrion API ai_use_update (PATCH /ai_uses/{id}): Changes fields of an AI use."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_use_update

`PATCH /api/atrion/v1/ai_uses/{id}`

Changes fields of an AI use. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `ai_use_update` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai_use.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `provider` | Value: id or code |  | Provider |
| `model` | string |  | Own model of the use; empty: the model of the provider. |
| `daily_limit` | integer |  | How often a day atrion asks the provider at most, for a use with by_atrion. |
| `active` | boolean |  | On |
