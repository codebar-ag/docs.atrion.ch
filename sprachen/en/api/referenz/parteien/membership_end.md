---
description: "atrion API membership_end (POST /memberships/{id}/end): Ends a membership on a date with a reason, optionally with a successor."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_end

`POST /api/atrion/v1/memberships/{id}/end`

Ends a membership on a date with a reason, optionally with a successor. The membership stays in the history.

| Property | Value |
|---|---|
| MCP tool | `membership_end` |
| Right | atrion User |
| Type | writing |
| Operation | `membership.end` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_end` | date | yes | Last day of the membership. |
| `end_reason` | Value: id or code (`sale`, `death`, `divorce`, `left`, `other`) | yes | Why it ends: id or code of atrion.master.membership.end.reason. |
| `successor` | object |  | Who takes over from the day after date_end. Needed when the party would otherwise fall below its minimum: every party keeps at least one member, a community as many as its kind asks for. |
| `successor.contact` | uuid | yes | Id of the contact who takes over. |
| `successor.role` | Value: id or code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Role: id or code; default the role of the ended membership. |
| `successor.share` | object or null |  | Share as a fraction as in the land register, e.g. 1/3 or 50/1000; at most the whole, 1/1. |
