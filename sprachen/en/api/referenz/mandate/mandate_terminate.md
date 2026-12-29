---
description: "atrion API mandate_terminate (POST /mandates/{id}/terminate): Terminates an active mandate to date_end, the last day of its management."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Terminates an active mandate to date_end, the last day of its management. No property stays managed in it: end them first or with end_properties. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `mandate_terminate` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `mandate.terminate` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_end` | date | yes | Last day of the management. |
| `end_properties` | boolean |  | True: the properties still in draft or active end with the mandate, on date_end. Without it a mandate with such properties is refused, and the answer names them. |
| `hand_over_leases` | boolean |  | With end_properties, as in property.end: true hands the leases that run on over to the next management; without it they refuse the termination. |
| `termination_date` | date | yes | Day the termination was given. |
| `termination_reason` | Value: id or code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | yes | Why the mandate ends: id or code; unknown for imported legacy data. |
