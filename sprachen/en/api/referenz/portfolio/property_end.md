---
description: "atrion API property_end (POST /properties/{id}/end): Ends a property in draft or active on a day, with a reason: its occupancy and ownership end the same …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_end

`POST /api/atrion/v1/properties/{id}/end`

Ends a property in draft or active on a day, with a reason: its occupancy and ownership end the same day; an end that lies ahead is recorded until then. property.reactivate takes it back, archive it afterwards. Only atrion Administrator.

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
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_end` | date | yes | Last day of the management of the property. A day that has passed ends it at once. Until and including today or a later day it stays in its status and is managed as usual, only that nothing begins after that day; the night after, it ends. Given again, the day moves. |
| `hand_over_leases` | boolean |  | True: the leases that then run on after date_end go to the next management. They end here on date_end without a termination (lease: handed_over); leases in draft or starting later are archived. Without it such leases refuse the end, and the answer names them. |
| `reason` | string | yes | Why it ends, e.g. sale or demolition. |
