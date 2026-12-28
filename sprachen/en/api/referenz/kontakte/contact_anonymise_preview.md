---
description: "atrion API contact_anonymise_preview (POST /contacts/{id}/anonymise_preview): Shows what anonymising a contact would empty, what stays and why, and every …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_anonymise_preview

`POST /api/atrion/v1/contacts/{id}/anonymise_preview`

Shows what anonymising a contact would empty, what stays and why, and every reason that keeps it from being anonymised (running lease, retention of a mandate). Changes nothing.

| Property | Value |
|---|---|
| MCP tool | `contact_anonymise_preview` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `contact.anonymise_preview` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
