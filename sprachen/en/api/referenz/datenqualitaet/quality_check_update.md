---
description: "atrion API quality_check_update (PATCH /quality_checks/{id}): Changes fields of a data check."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_check_update

`PATCH /api/atrion/v1/quality_checks/{id}`

Changes fields of a data check. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `quality_check_update` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `quality_check.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `batch_size` | integer |  | Records checked before the findings are saved, 1 to 1000; for checks that ask a register online. |
| `enabled` | boolean |  | True: it runs in the background at its interval. |
| `interval` | string: `daily`, `weekly`, `monthly` |  | Interval |
| `name` | string |  | Name |
| `purpose` | string |  | What the check looks for. |
