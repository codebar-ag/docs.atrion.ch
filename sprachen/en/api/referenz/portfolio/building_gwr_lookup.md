---
description: "atrion API building_gwr_lookup (POST /buildings/{id}/gwr_lookup): Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_gwr_lookup

`POST /api/atrion/v1/buildings/{id}/gwr_lookup`

Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID when set, else by street, number and postcode. With apply, one building found (or the egid chosen) gives EGID, year built and floors; otherwise the result waits on the check list of missing ids. When the GWR cannot be asked, nothing is changed.

| Property | Value |
|---|---|
| MCP tool | `building_gwr_lookup` |
| Right | atrion User |
| Type | writing |
| Operation | `building.gwr_lookup` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `apply` | boolean |  | Take EGID, year built and floors when exactly one building is found or egid is given. |
| `egid` | integer |  | Look up this EGID instead of the building's own EGID or address, e.g. one of several found. |
