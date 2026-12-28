---
description: "atrion API setting_reset (POST /settings/{id}/reset): Resets a setting to its default, or with mandate removes the own value of that mandate."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# setting_reset

`POST /api/atrion/v1/settings/{id}/reset`

Resets a setting to its default, or with mandate removes the own value of that mandate. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `setting_reset` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `setting.reset` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `mandate` | uuid |  | Remove the own value of this mandate; the value of the instance applies again. |
