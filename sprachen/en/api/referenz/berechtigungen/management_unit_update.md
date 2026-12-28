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
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `address_contact` | Value: id or code |  | Address and sender of letters from this unit. |
| `code` | string |  | Fixed technical key; without it the unit takes the next free number (start in the settings). |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `letterhead_color` | string |  | Color of the name and the titles, e.g. #0B1F3A. |
| `letterhead_font` | string: `outfit`, `open_sans`, `roboto` |  | Font |
| `letterhead_footer` | string |  | At the bottom of every page; the sender line when empty. |
| `letterhead_line_color` | string |  | Color of the lines in tables and above the footer, e.g. #C3CFDB. |
| `letterhead_logo` | string |  | The image file (PNG, JPEG or SVG), base64 encoded; null removes the logo. |
| `letterhead_place` | string |  | In front of the date; the city of the unit when empty. |
| `letterhead_sender` | string |  | The lines at the top right of the documents; the address of the unit when empty. |
| `letterhead_sender_line` | string |  | One line above the recipient in the address window; name and address of the unit when empty. |
| `letterhead_window` | string: `right`, `left` |  | Side of the window of the envelopes; SN 010130 allows both. |
| `name` | string |  | Name |
| `sequence` | integer |  | Sequence |
| `teams` | List of Value: id or code |  | The teams that work for this unit; their members see its mandates. |
