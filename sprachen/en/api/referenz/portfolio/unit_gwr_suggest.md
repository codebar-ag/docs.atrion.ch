---
description: "atrion API unit_gwr_suggest (POST /buildings/{id}/gwr_suggest): Proposes the EWID of the units of a building that have a type with EWID and none yet: the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_gwr_suggest

`POST /api/atrion/v1/buildings/{id}/gwr_suggest`

Proposes the EWID of the units of a building that have a type with EWID and none yet: the dwellings of the GWR for the building's EGID are scored against each unit by floor, rooms, area (±5 %) and dwelling number. A pair that is the only best for both with a score of at least 0.9 is taken with apply (and the empty dwelling numbers with it); the others wait on the check list of missing ids. When the GWR cannot be asked, nothing is changed.

| Property | Value |
|---|---|
| MCP tool | `unit_gwr_suggest` |
| Right | atrion User |
| Type | writing |
| Operation | `unit.gwr_suggest` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `apply` | boolean |  | Take every EWID that matches clearly. |
