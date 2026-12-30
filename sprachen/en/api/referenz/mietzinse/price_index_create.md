---
description: "atrion API price_index_create (POST /price_indexes): Creates a consumer price index (LIK)."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_create

`POST /api/atrion/v1/price_indexes`

Creates a consumer price index (LIK). With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `price_index_create` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `price_index.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `base_month` | date | yes | Index base: the month whose index is 100. Only values on the same base can be compared. |
| `month` | date | yes | First day of the month. |
| `published_on` | date |  | Null counts as published from the second month after the month. |
| `value` | number | yes | Total index of the Federal Statistical Office (BFS). A value changed here stays, whatever an update brings. |
