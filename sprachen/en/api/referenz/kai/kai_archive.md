---
description: "atrion API kai_archive (POST /op/kai.archive): Archives a conversation with Kai, with or without feedback of the person."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_archive

`POST /api/atrion/v1/op/kai.archive`

Archives a conversation with Kai, with or without feedback of the person. The atrion Administrators read the feedback in the audit log.

| Property | Value |
|---|---|
| MCP tool | `kai_archive` |
| Right | atrion_kai.group_kai |
| Type | writing |
| Operation | `kai.archive` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `feedback` | string: `good`, `bad` |  | Whether the conversation helped. Only what the person said, never your own view. |
| `feedback_text` | string |  | What was good or wrong, in the words of the person; only with feedback. |
| `id` | uuid | yes | Id of the conversation. |
