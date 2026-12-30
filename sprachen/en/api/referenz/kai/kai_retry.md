---
description: "atrion API kai_retry (POST /op/kai.retry): Asks the questions of a conversation that Kai could not answer again, without waiting: read the answer with …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_retry

`POST /api/atrion/v1/op/kai.retry`

Asks the questions of a conversation that Kai could not answer again, without waiting: read the answer with kai.conversation.

| Property | Value |
|---|---|
| MCP tool | `kai_retry` |
| Right | atrion_kai.group_kai |
| Type | writing |
| Operation | `kai.retry` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | uuid | yes | Id of the conversation. |
