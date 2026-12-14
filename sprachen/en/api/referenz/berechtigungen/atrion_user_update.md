---
description: "atrion API atrion_user_update (PATCH /atrion_users/{id}): Changes fields of a user."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# atrion_user_update

`PATCH /api/atrion/v1/atrion_users/{id}`

Changes fields of a user. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `atrion_user_update` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `atrion_user.update` version 1 |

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
| `management_units` | List of Value: id or code |  | An atrion User sees the mandates of these management units only. |
| `teams` | List of Value: id or code |  | The teams the user is a member of. |
