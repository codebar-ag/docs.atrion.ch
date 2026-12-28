---
description: "atrion API kai_search (POST /op/kai.search): Finds passages about Swiss real estate management in the knowledge of Kai: laws, rulings, authorities, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_search

`POST /api/atrion/v1/op/kai.search`

Finds passages about Swiss real estate management in the knowledge of Kai: laws, rulings, authorities, textbooks and articles on tenancy, condominium, administration, construction and valuation. Every passage has a short quote and its source: name the source with whatever you take from it.

| Property | Value |
|---|---|
| MCP tool | `kai_search` |
| Right | atrion_kai.group_kai |
| Type | reading |
| Operation | `kai.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `limit` | integer |  | Passages at most. |
| `text` | string | yes | Question or words, in any language. |
