---
description: "atrion API target_rent_preview_from_leases (POST /op/target_rent.preview_from_leases): Shows which target rents target_rent.create_from_leases would create, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_preview_from_leases

`POST /api/atrion/v1/op/target_rent.preview_from_leases`

Shows which target rents target_rent.create_from_leases would create, and which units it leaves as they are and why. Saves nothing.

| Property | Value |
|---|---|
| MCP tool | `target_rent_preview_from_leases` |
| Right | atrion User |
| Type | reading |
| Operation | `target_rent.preview_from_leases` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `mandate` | uuid |  | Only the units of this mandate. |
| `property` | uuid |  | Only the units of this property. |
| `units` | List of uuid |  | Only these units; without units, property and mandate all you may see. |
