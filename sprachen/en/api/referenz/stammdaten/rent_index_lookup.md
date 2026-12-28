---
description: "atrion API rent_index_lookup (POST /op/rent_index.lookup): The two figures a rent in Switzerland is based on, for one day: the mortgage reference interest …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_index_lookup

`POST /api/atrion/v1/op/rent_index.lookup`

The two figures a rent in Switzerland is based on, for one day: the mortgage reference interest rate in force and the last published consumer price index. Changes nothing.

| Property | Value |
|---|---|
| MCP tool | `rent_index_lookup` |
| Right | atrion User |
| Type | reading |
| Operation | `rent_index.lookup` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `base_month` | date |  | Index base of the price index, to compare it with an earlier value on that base; without it, the base the BFS published on at that time. |
| `date` | date | yes | The day to look up. |
