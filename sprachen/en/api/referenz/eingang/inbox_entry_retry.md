---
description: "atrion API inbox_entry_retry (POST /inbox_entries/{id}/retry): Reads and recognises a document of the inbox once more in the background, more thoroughly …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_retry

`POST /api/atrion/v1/inbox_entries/{id}/retry`

Reads and recognises a document of the inbox once more in the background, more thoroughly than the first time: after an error or when its text or data are wrong. Data already given stay. Refused while it is being read, more than five times a day for one document, and once the data of an anonymised person were erased from it.

| Property | Value |
|---|---|
| MCP tool | `inbox_entry_retry` |
| Right | atrion_inbox.group_inbox |
| Type | writing |
| Operation | `inbox_entry.retry` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
