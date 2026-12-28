---
description: "atrion API kai_source (POST /op/kai.source): Shows one source of Kai: where it is from, its date, what changed in the law since and short quotes of its …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_source

`POST /api/atrion/v1/op/kai.source`

Shows one source of Kai: where it is from, its date, what changed in the law since and short quotes of its passages. The whole text is in the original.

| Property | Value |
|---|---|
| MCP tool | `kai_source` |
| Right | atrion_kai.group_kai |
| Type | reading |
| Operation | `kai.source` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer | yes | Number of the source. |
| `text` | string |  | Only passages with these words. |
