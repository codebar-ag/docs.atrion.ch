---
description: "atrion API address_check (POST /op/address.check): Checks addresses against the street directory of Swiss Post: postcode, street and house number, tolerant …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_check

`POST /api/atrion/v1/op/address.check`

Checks addresses against the street directory of Swiss Post: postcode, street and house number, tolerant of abbreviations (Str., St.), accents and small typos, with the spelling Swiss Post uses. Changes nothing. Refused (rule-violation) while the street directory of Swiss Post is not loaded.

| Property | Value |
|---|---|
| MCP tool | `address_check` |
| Right | atrion User |
| Type | reading |
| Operation | `address.check` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | List of object | yes | The addresses, at most 500. |
