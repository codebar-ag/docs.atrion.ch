---
description: "atrion API gwr_missing (POST /op/gwr.missing): The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_missing

`POST /api/atrion/v1/op/gwr.missing`

The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) of properties in draft or active, each with its open proposal from building.gwr_lookup or unit.gwr_suggest. Take a proposal with gwr.take, drop it with quality_finding.ignore.

| Property | Value |
|---|---|
| MCP tool | `gwr_missing` |
| Right | atrion User |
| Type | reading |
| Operation | `gwr.missing` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `cursor` | string |  | next_cursor of the previous page, to get the next one. |
| `kind` | string: `egid`, `ewid` |  | Only buildings (egid) or only units (ewid). |
| `limit` | integer |  | Entries per page, at most 200. |
| `mandate` | uuid |  | Only this mandate: its id. |
