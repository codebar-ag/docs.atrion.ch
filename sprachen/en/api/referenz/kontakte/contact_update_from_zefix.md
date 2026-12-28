---
description: "atrion API contact_update_from_zefix (POST /contacts/{id}/update_from_zefix): Updates a company from ZEFIX, the central business name index of the Swiss …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_update_from_zefix

`POST /api/atrion/v1/contacts/{id}/update_from_zefix`

Updates a company from ZEFIX, the central business name index of the Swiss commercial registers: by its UID, else by its name when exactly one entry carries exactly that name. Writes name, UID, commercial register number, legal form, address and register status; the update is logged on the contact. Not found when ZEFIX has no such entry; refused for a contact person or when the ZEFIX access is not set in the settings.

| Property | Value |
|---|---|
| MCP tool | `contact_update_from_zefix` |
| Right | atrion User |
| Type | writing |
| Operation | `contact.update_from_zefix` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
