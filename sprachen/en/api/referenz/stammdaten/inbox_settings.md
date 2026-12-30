---
description: "atrion API inbox_settings (POST /op/inbox.settings): Shows the e-mail address of the inbox and whose e-mails it takes."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_settings

`POST /api/atrion/v1/op/inbox.settings`

Shows the e-mail address of the inbox and whose e-mails it takes. Only the administrator of the settings.

| Property | Value |
|---|---|
| MCP tool | `inbox_settings` |
| Right | base.group_system |
| Type | reading |
| Operation | `inbox.settings` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
