---
description: "atrion API management_unit_update (PATCH /management_units/{id}): Changes fields of a management unit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_update

`PATCH /api/atrion/v1/management_units/{id}`

Changes fields of a management unit. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `management_unit_update` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `management_unit.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `address_contact` | Value: id or code |  | Address and sender of letters from this unit. |
| `code` | string |  | Fixed technical key; without it the unit takes the next free number (start in the settings). |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `name` | string |  | Name |
| `sequence` | integer |  | Sequence |
| `teams` | List of Value: id or code |  | The teams that work for this management unit. |
| `users` | List of Value: id or code |  | atrion Users who see the mandates of this management unit. |
