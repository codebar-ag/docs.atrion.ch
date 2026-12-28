---
description: "atrion API unit_archive (POST /units/{id}/archive): Archives a unit with its last day and a reason: its occupancy ends that day and its status is ended."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_archive

`POST /api/atrion/v1/units/{id}/archive`

Archives a unit with its last day and a reason: its occupancy ends that day and its status is ended. Nothing is deleted. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `unit_archive` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `unit.archive` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_end` | date |  | Last day the unit exists, yesterday or earlier; default yesterday. Its occupancy ends that day. |
| `reason` | string | yes | Why, e.g. merged with 12/102. |
| `successors` | List of uuid |  | Units of the same property that replace it: the unit it was merged into, or the units it was split into. |
