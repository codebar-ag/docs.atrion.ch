---
description: "atrion API inbox_rule_update (PATCH /inbox_rules/{id}): Changes fields of an inbox rule."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_rule_update

`PATCH /api/atrion/v1/inbox_rules/{id}`

Changes fields of an inbox rule. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `inbox_rule_update` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `inbox_rule.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `filing` | string: `check`, `auto` |  | check: a person always files it; auto: atrion files it alone when everything is clear. |
| `task` | string |  | What is to do then. |
| `task_user` | Value: id or code |  | Who gets a task at every filed document. |
