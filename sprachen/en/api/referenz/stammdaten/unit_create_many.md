---
description: "atrion API unit_create_many (POST /op/unit.create_many): Creates up to 500 units in one go, all or none, e.g."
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
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `units` | List of object | yes | Up to 500 units, each as for unit.create. |
