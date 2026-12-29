---
description: "atrion API property_vat_share (POST /properties/{id}/vat_share): Opted share of a property on a key date for the input tax, by area and by net rent."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_vat_share

`POST /api/atrion/v1/properties/{id}/vat_share`

Opted share of a property on a key date for the input tax, by area and by net rent. It counts the leases that run that day; vacant units are not in it. Which of the two shares applies is decided by the accounting.

| Property | Value |
|---|---|
| MCP tool | `property_vat_share` |
| Right | atrion User |
| Type | reading |
| Operation | `property.vat_share` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `at` | date |  | Key date; default today. |
