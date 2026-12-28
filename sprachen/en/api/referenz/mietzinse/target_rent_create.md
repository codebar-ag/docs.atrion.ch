---
description: "atrion API target_rent_create (POST /target_rents): Creates a target rent."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_create

`POST /api/atrion/v1/target_rents`

Creates a target rent. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `target_rent_create` |
| Right | atrion User |
| Type | writing |
| Operation | `target_rent.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `components` | List of object | yes | The complete list of components, each one once. |
| `date_end` | date |  | Last day; null while open. |
| `date_start` | date |  | First day; default today. The open target rent of the unit ends the day before. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `note` | string |  | Note. |
| `unit` | Value: id or code | yes | Unit: its id. |
