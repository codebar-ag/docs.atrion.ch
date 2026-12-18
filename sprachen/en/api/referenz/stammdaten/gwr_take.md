---
description: "atrion API gwr_take (POST /op/gwr.take): Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_take

`POST /api/atrion/v1/op/gwr.take`

Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a unit the EWID and its empty dwelling numbers as in unit.gwr_suggest. Without choice the best candidate is taken.

| Property | Value |
|---|---|
| MCP tool | `gwr_take` |
| Right | atrion User |
| Type | writing |
| Operation | `gwr.take` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `choice` | integer |  | The EGID or EWID to take among the candidates; default the best one. |
| `proposal` | uuid | yes | Id of the proposal, from gwr.missing. |
