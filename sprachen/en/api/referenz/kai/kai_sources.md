---
description: "atrion API kai_sources (POST /op/kai.sources): Lists the sources in the knowledge of Kai with their art, title, number, origin, date and status, the newest …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_sources

`POST /api/atrion/v1/op/kai.sources`

Lists the sources in the knowledge of Kai with their art, title, number, origin, date and status, the newest first, and how many there are of each kind, topic, art, origin, status and year.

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
| `art` | string |  | Only sources of this art, e.g. Gesetz: its code from filters.arts. |
| `descending` | boolean |  | With sort: the other way round. |
| `historical` | boolean |  | Also what does not hold any more; false leaves it out, unless status asks for it. |
| `kind` | string |  | Only sources of this kind: its code from kinds. |
| `limit` | integer |  | Sources at most. |
| `offset` | integer |  | Sources to skip. |
| `origin` | string: `CH`, `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` |  | Only sources from the Confederation (CH) or from this canton. |
| `sort` | string: `art`, `title`, `number`, `origin`, `date`, `status` |  | Sort by this; without it the newest first. What does not have it comes last. |
| `status` | string: `current`, `partly_outdated`, `past`, `future`, `unchecked` |  | Only sources with this status. |
| `text` | string |  | Words of the title, number, origin, date, topic or author. |
| `topic` | string |  | Only sources of this topic: its code from topics. |
| `year` | integer |  | Only sources whose date is in this year. |
