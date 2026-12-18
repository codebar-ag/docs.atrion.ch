---
description: "atrion API gwr_missing (POST /op/gwr.missing): The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_missing

`POST /api/atrion/v1/op/gwr.missing`

The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) of properties in draft or active, each with its open proposal from building.gwr_lookup or unit.gwr_suggest. Take a proposal with gwr.take, drop it with gwr.dismiss.

| Property | Value |
|---|---|
| MCP tool | `gwr_missing` |
| Right | atrion User |
| Type | reading |
| Operation | `gwr.missing` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `kind` | string: `egid`, `ewid` |  | Only buildings (egid) or only units (ewid). |
| `limit` | integer |  | At most this many entries. |
| `mandate` | uuid |  | Only this mandate: its id. |
| `offset` | integer |  | Skip this many entries. |
