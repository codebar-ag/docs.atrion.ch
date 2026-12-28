---
description: "atrion API relation_correct (POST /relations/{id}/correct): Corrects kind or dates of a relation afterwards, with a required note."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_correct

`POST /api/atrion/v1/relations/{id}/correct`

Corrects kind or dates of a relation afterwards, with a required note.

| Property | Value |
|---|---|
| MCP tool | `relation_correct` |
| Right | atrion User |
| Type | writing |
| Operation | `relation.correct` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `correction_note` | string | yes | Why the data is corrected. |
| `date_end` | date or null |  | Corrected end; null makes it run again. |
| `date_start` | date |  | Corrected start. |
| `end_reason` | Value: id or code (`lifted`, `revoked`, `death`, `separation`, `other`) or null |  | Corrected end reason. |
| `relation_type` | Value: id or code (`deputy`, `guardian`, `parents`, `attorney`, `executor`, `spouse`, `registered_partner`, `life_partner`) |  | Corrected kind: id or code of atrion.master.relation.type. |
