---
description: "atrion API master_industry_update (PATCH /master_industries/{id}): Changes fields of a industry or occupation."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_industry_update

`PATCH /api/atrion/v1/master_industries/{id}`

Changes fields of a industry or occupation. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `master_industry_update` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `master_industry.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | string |  | Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `name` | string |  | Name |
| `sequence` | integer |  | Sequence |
