---
description: "atrion API house_knowledge_create (POST /house_knowledge): Creates a text of the house knowledge."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# house_knowledge_create

`POST /api/atrion/v1/house_knowledge`

Creates a text of the house knowledge. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `house_knowledge_create` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `house_knowledge.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | date |  | The day the text was right. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `management_unit` | Value: id or code | yes | Only people whose teams work for this management unit get answers from it. |
| `name` | string | yes | Title |
| `text` | string | yes | Text |
