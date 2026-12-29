---
description: "atrion API unit_create_many (POST /op/unit.create_many): Creates up to 500 units in one go, all or none, e.g. a new building with its apartments and parking …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_create_many

`POST /api/atrion/v1/op/unit.create_many`

Creates up to 500 units in one go, all or none, e.g. a new building with its apartments and parking spaces. Numbers left out continue per property.

| Property | Value |
|---|---|
| MCP tool | `unit_create_many` |
| Right | atrion User |
| Type | writing |
| Operation | `unit.create_many` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `units` | List of object | yes | Up to 500 units, each as for unit.create. |
