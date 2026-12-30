---
description: "atrion API ai_closing_close (POST /op/ai_closing.close): Closes a month: holds its AI usage and costs for the invoice, for good."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_closing_close

`POST /api/atrion/v1/op/ai_closing.close`

Closes a month: holds its AI usage and costs for the invoice, for good. Refused while a call of the month has no price; one logged afterwards counts in the next open month. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `ai_closing_close` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai_closing.close` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `month` | date | yes | First day of the month to close; the month is over. |
