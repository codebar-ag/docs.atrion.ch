---
description: "atrion API zefix_lookup (POST /op/zefix.lookup): The details of one ZEFIX entry by its UID, with the legal address and, for a company taken over, its …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# zefix_lookup

`POST /api/atrion/v1/op/zefix.lookup`

The details of one ZEFIX entry by its UID, with the legal address and, for a company taken over, its successors. Uses the access set in atrion; changes nothing.

| Property | Value |
|---|---|
| MCP tool | `zefix_lookup` |
| Right | atrion User |
| Type | reading |
| Operation | `zefix.lookup` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `uid` | string | yes | UID, CHE-123.456.789. |
