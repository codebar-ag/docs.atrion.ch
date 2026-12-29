---
description: "atrion API document_enclosure_archive (POST /document_enclosures/{id}/archive): Archives an enclosure."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_archive

`POST /api/atrion/v1/document_enclosures/{id}/archive`

Archives an enclosure. It stays stored and can be restored in atrion; nothing is deleted.

| Property | Value |
|---|---|
| MCP tool | `document_enclosure_archive` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `document_enclosure.archive` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
