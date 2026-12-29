---
description: "atrion API inbox_entry_create (POST /inbox_entries): Creates an inbox entry."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_create

`POST /api/atrion/v1/inbox_entries`

Creates an inbox entry. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `inbox_entry_create` |
| Right | atrion_inbox.group_inbox |
| Type | writing |
| Operation | `inbox_entry.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | string | yes | The file in base64. |
| `name` | string |  | File name with its extension. On update null lets atrion name it again. |
