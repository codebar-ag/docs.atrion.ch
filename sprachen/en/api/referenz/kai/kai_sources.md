---
description: "atrion API kai_sources (POST /op/kai.sources): Lists the sources in the knowledge of Kai with their kind, topic and date, the newest first, and how many …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_sources

`POST /api/atrion/v1/op/kai.sources`

Lists the sources in the knowledge of Kai with their kind, topic and date, the newest first, and how many there are of each kind and topic.

| Property | Value |
|---|---|
| MCP tool | `kai_sources` |
| Right | atrion_kai.group_kai |
| Type | reading |
| Operation | `kai.sources` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `kind` | string |  | Only sources of this kind: its code from kinds. |
| `limit` | integer |  | Sources at most. |
| `offset` | integer |  | Sources to skip. |
| `text` | string |  | Words of the title, topic or author. |
| `topic` | string |  | Only sources of this topic: its code from topics. |
