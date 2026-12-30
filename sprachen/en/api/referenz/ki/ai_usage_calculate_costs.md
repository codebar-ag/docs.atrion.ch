---
description: "atrion API ai_usage_calculate_costs (POST /op/ai_usage.calculate_costs): Calculates the costs of the calls that have none (cost_state missing) and for which …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_calculate_costs

`POST /api/atrion/v1/op/ai_usage.calculate_costs`

Calculates the costs of the calls that have none (cost_state missing) and for which the price list has a price now. Costs that are there never change. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `ai_usage_calculate_costs` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai_usage.calculate_costs` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
