---
description: "atrion API kai_conversations (POST /op/kai.conversations): Lists the conversations with Kai of the person who asks, nobody else's."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_conversations

`POST /api/atrion/v1/op/kai.conversations`

Lists the conversations with Kai of the person who asks, nobody else's.

| Property | Value |
|---|---|
| MCP tool | `kai_conversations` |
| Right | atrion_kai.group_kai |
| Type | reading |
| Operation | `kai.conversations` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `archived` | boolean |  | True: the archived ones instead. |
| `limit` | integer |  | Conversations at most. |
| `offset` | integer |  | Conversations to skip. |
| `text` | string |  | Words of the title or of a question. |
