---
description: "atrion API unit_archive (POST /units/{id}/archive): Closes a unit from a day with a reason and archives it: its occupancy ends the day before and its status …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_archive

`POST /api/atrion/v1/units/{id}/archive`

Closes a unit from a day with a reason and archives it: its occupancy ends the day before and its status is closed. Nothing is deleted. Only atrion Administrator.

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
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | date |  | First day the unit no longer exists, today or earlier; default today. Its occupancy ends the day before. |
| `reason` | string | yes | Why, e.g. merged with 12/102. |
