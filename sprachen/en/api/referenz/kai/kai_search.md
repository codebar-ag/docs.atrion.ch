---
description: "atrion API kai_search (POST /op/kai.search): Finds passages about Swiss real estate management in the knowledge of Kai: laws, rulings, authorities, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_search

`POST /api/atrion/v1/op/kai.search`

Finds passages about Swiss real estate management in the knowledge of Kai: laws, rulings, authorities, textbooks and articles on tenancy, condominium, administration, construction and valuation. Every passage has a short quote and its source: with whatever you take from it name the office or author, the title and the date, with the link. standing says whether it still holds.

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
| `canton` | string: `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` |  | Leave out the rules of all other cantons. Without country and canton every passage says its own. |
| `country` | string: `CH` |  | Whose law counts. Without canton: all of the country, so no cantonal rules but those of cantons the text names or compares. |
| `history` | boolean |  | Also what applied before, for a question about the past or about a change; the rule of today comes with it. Without it the words of the text decide. |
| `limit` | integer |  | Passages at most. |
| `municipality` | string: `2881`, `2821`, `2763`, `2882`, `2846`, `2886`, `2887`, `2828`, `2889`, `2829`, `2891`, `2892`, `2831`, `2858`, `2859`, `2861`, `2863`, `2834`, `2869` |  | BFS number of the municipality whose rules count. Without it only those of a municipality the text names; no rule of another municipality is ever found. |
| `text` | string | yes | Question or words, in any language. German terms of the law and the article find most: «Mietzinsherabsetzung Mangel OR 259d». |
