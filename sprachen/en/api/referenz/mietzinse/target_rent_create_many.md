---
description: "atrion API target_rent_create_many (POST /op/target_rent.create_many): Creates up to 500 target rents in one go, all or none, e.g. those of a property or of …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_create_many

`POST /api/atrion/v1/op/target_rent.create_many`

Creates up to 500 target rents in one go, all or none, e.g. those of a property or of a takeover from another system. Every error names the unit and the field, e.g. rents[3].components[0].amount; dry_run only checks and returns all errors. From Rimo: nettoneu is the component net, nkneu advance_ancillary; with onlybtoneu, btoneu is net.

| Property | Value |
|---|---|
| MCP tool | `target_rent_create_many` |
| Right | atrion User |
| Type | writing |
| Operation | `target_rent.create_many` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `rents` | List of object | yes | Up to 500 target rents, each as for target_rent.create. |
