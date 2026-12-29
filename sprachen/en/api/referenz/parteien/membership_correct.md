---
description: "atrion API membership_correct (POST /memberships/{id}/correct): Corrects dates, share or role of a membership afterwards, with a required note."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_correct

`POST /api/atrion/v1/memberships/{id}/correct`

Corrects dates, share or role of a membership afterwards, with a required note.

| Property | Value |
|---|---|
| MCP tool | `membership_correct` |
| Right | atrion User |
| Type | writing |
| Operation | `membership.correct` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `correction_note` | string | yes | Why the data is corrected. |
| `date_end` | date or null |  | Corrected end; null makes it current again. |
| `date_start` | date or null |  | Corrected start; null: nobody knows since when. |
| `end_reason` | Value: id or code (`sale`, `death`, `divorce`, `left`, `other`) or null |  | Corrected end reason. |
| `role` | Value: id or code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Corrected role: id or code of atrion.master.membership.role. |
| `share` | object or null |  | Corrected share as a fraction; null removes it. |
