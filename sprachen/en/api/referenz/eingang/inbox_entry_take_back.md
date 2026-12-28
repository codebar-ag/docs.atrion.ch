---
description: "atrion API inbox_entry_take_back (POST /inbox_entries/{id}/take_back): Takes a filed document back into the inbox, for example when it was filed at the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_take_back

`POST /api/atrion/v1/inbox_entries/{id}/take_back`

Takes a filed document back into the inbox, for example when it was filed at the wrong mandate: no record shows it any more, its reference stays. A new version is not taken back.

| Property | Value |
|---|---|
| MCP tool | `inbox_entry_take_back` |
| Right | atrion_inbox.group_inbox |
| Type | writing |
| Operation | `inbox_entry.take_back` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
