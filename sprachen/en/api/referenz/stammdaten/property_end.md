---
description: "atrion API property_end (POST /properties/{id}/end): Ends a property in draft or active on a day, with a reason: its occupancy and ownership end the same day."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_end

`POST /api/atrion/v1/properties/{id}/end`

Ends a property in draft or active on a day, with a reason: its occupancy and ownership end the same day. Archive it afterwards. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `property_end` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `property.end` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | date | yes | Last day of the management of the property. |
| `reason` | string | yes | Why it ends, e.g. sale or demolition. |
