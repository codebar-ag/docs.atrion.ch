---
description: "atrion API ai_price_delete_mistake (POST /ai_prices/{id}/delete_mistake): Deletes a price captured by mistake, for good: only while no call was calculated …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_price_delete_mistake

`POST /api/atrion/v1/ai_prices/{id}/delete_mistake`

Deletes a price captured by mistake, for good: only while no call was calculated with it. A used one is archived in its form. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `ai_price_delete_mistake` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai_price.delete_mistake` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |
