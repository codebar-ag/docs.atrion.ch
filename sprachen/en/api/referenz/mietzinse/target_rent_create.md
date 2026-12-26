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
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `components` | List of object | yes | The complete list of components, each one once. |
| `unit` | Value: id or code | yes | Unit: its id. |
| `date_start` | date |  | First day; default today. The open target rent of the unit ends the day before. |
| `date_end` | date |  | Last day; null while open. |
| `note` | string |  | Note. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
