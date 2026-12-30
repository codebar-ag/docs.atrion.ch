---
description: "atrion API reference_rate_create (POST /reference_rates): Creates a mortgage reference interest rate."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# reference_rate_create

`POST /api/atrion/v1/reference_rates`

Creates a mortgage reference interest rate. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `reference_rate_create` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `reference_rate.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_start` | date | yes | First day the rate is in force; it stays until the next one. |
| `rate` | number | yes | Rate in percent, in steps of 0.25. |
| `source_url` | string |  | Publication of the Federal Office for Housing (BWO); without it the page of the office. |
