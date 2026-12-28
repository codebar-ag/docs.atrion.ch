---
description: "atrion API gwr_dismiss (POST /op/gwr.dismiss): Dismisses a GWR proposal of the check list that does not fit; the building or unit stays on the list without …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_dismiss

`POST /api/atrion/v1/op/gwr.dismiss`

Dismisses a GWR proposal of the check list that does not fit; the building or unit stays on the list without proposal until it is looked up again.

| Property | Value |
|---|---|
| MCP tool | `gwr_dismiss` |
| Right | atrion User |
| Type | writing |
| Operation | `gwr.dismiss` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error the request runs again. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `proposal` | uuid | yes | Id of the proposal, from gwr.missing. |
