---
description: "atrion API setting_update (PATCH /settings/{id}): Changes fields of a setting."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# setting_update

`PATCH /api/atrion/v1/settings/{id}`

Changes fields of a setting. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `setting_update` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `setting.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `mandate` | uuid |  | Set the own value of this mandate instead of the value of the instance. |
| `value` | object | yes | The new value: true or false, a number or a text, by the type of the setting. An empty text is no value: the default applies. |
