---
description: "atrion API master_industry_create (POST /master_industries): Creates a industry or occupation."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_industry_create

`POST /api/atrion/v1/master_industries`

Creates a industry or occupation. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `master_industry_create` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `master_industry.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | string | yes | Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `name` | string | yes | Name |
| `sequence` | integer |  | Sequence |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_date` | date-time |  | Imported on |
