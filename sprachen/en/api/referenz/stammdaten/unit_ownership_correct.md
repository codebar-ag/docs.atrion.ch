---
description: "atrion API unit_ownership_correct (POST /unit_ownerships/{id}/correct): Corrects share, dates or end reason of the ownership of a unit captured wrongly, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_correct

`POST /api/atrion/v1/unit_ownerships/{id}/correct`

Corrects share, dates or end reason of the ownership of a unit captured wrongly, with a required note. The rules of every day still hold. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `unit_ownership_correct` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `unit_ownership.correct` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `share` | number |  | Corrected share. |
| `date_start` | date |  | Corrected start. |
| `date_end` | date or null |  | Corrected end; null makes it current again. |
| `end_reason` | Value: id or code (`sale`, `death`, `divorce`, `left`, `other`) or null |  | Corrected end reason. |
| `correction_note` | string | yes | Why it is corrected. |
