---
description: "atrion API inbox_configure (POST /op/inbox.configure): Changes the e-mail address of the inbox and whose e-mails it takes."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_configure

`POST /api/atrion/v1/op/inbox.configure`

Changes the e-mail address of the inbox and whose e-mails it takes. What is left out stays as it is. Only the administrator of the settings.

| Property | Value |
|---|---|
| MCP tool | `inbox_configure` |
| Right | base.group_system |
| Type | writing |
| Operation | `inbox.configure` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `accept` | string: `everyone`, `partners`, `employees` |  | Whose e-mails it takes; «employees» only with Odoo's app Employees. |
| `address` | string or null |  | The part before the @, e.g. documents; null: the inbox takes no e-mails. |
