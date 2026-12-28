---
description: "atrion API gwr_search (POST /op/gwr.search): Searches the federal register of buildings and dwellings (GWR) by EGID, or by street, number and postcode, also …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_search

`POST /api/atrion/v1/op/gwr.search`

Searches the federal register of buildings and dwellings (GWR) by EGID, or by street, number and postcode, also for a building atrion does not have; changes nothing. For a building of atrion use building.gwr_lookup and unit.gwr_suggest.

| Property | Value |
|---|---|
| MCP tool | `gwr_search` |
| Right | atrion User |
| Type | reading |
| Operation | `gwr.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `egid` | integer |  | EGID; the address is not looked at then. |
| `house_number` | string |  | House number. |
| `street` | string |  | Street without the house number. |
| `zip` | string |  | Postcode. |
