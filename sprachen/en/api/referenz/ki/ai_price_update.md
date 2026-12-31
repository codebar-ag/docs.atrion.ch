---
description: "atrion API ai_price_update (PATCH /ai_prices/{id}): Changes fields of an AI price."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_price_update

`PATCH /api/atrion/v1/ai_prices/{id}`

Changes fields of an AI price. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `ai_price_update` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai_price.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_read_price` | number |  | A million tokens read from the cache, in the currency. The input price when left out of a new one. |
| `cache_write_price` | number |  | A million tokens written to the cache, in the currency. The input price when left out of a new one. |
| `chf_rate` | number |  | What one unit of the currency costs in CHF. A new price needs it, except in CHF, where it is 1. |
| `currency` | string: `CHF`, `USD`, `EUR` |  | Currency of the prices. USD when left out of a new one. |
| `date_start` | date |  | First day of the price. Today when left out of a new one. |
| `input_price` | number |  | A million tokens of the question, in the currency. |
| `markup_percent` | number |  | Added to the price of the provider, in percent. The one of the settings when left out of a new one. |
| `model` | string |  | Name of the model, as the calls have it (ai_usage.search). |
| `output_price` | number |  | A million tokens of the answer, in the currency. |
| `page_price` | number |  | 1,000 pages, in the currency, for a model that charges per page. |
| `provider` | Value: id or code |  | Provider |
