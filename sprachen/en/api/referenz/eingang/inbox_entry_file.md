---
description: "atrion API inbox_entry_file (POST /inbox_entries/{id}/file): Files a document of the inbox at its records, with a reference."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_file

`POST /api/atrion/v1/inbox_entries/{id}/file`

Files a document of the inbox at its records, with a reference. Refused while something is missing (see missing of inbox_entry.read). From then on it is a document (document.read) of its mandate.

| Property | Value |
|---|---|
| MCP tool | `inbox_entry_file` |
| Right | atrion_inbox.group_inbox |
| Type | writing |
| Operation | `inbox_entry.file` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
