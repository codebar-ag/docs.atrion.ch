---
description: "atrion API kai_restore (POST /op/kai.restore): Takes a conversation with Kai out of the archive."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_restore

`POST /api/atrion/v1/op/kai.restore`

Takes a conversation with Kai out of the archive.

| Property | Value |
|---|---|
| MCP tool | `kai_restore` |
| Right | atrion_kai.group_kai |
| Type | writing |
| Operation | `kai.restore` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | uuid | yes | Id of the conversation. |
