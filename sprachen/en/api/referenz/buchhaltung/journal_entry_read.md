---
description: "atrion API journal_entry_read (GET /journal_entries/{id}): Reads one invoice or journal entry by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_entry_read

`GET /api/atrion/v1/journal_entries/{id}`

Reads one invoice or journal entry by its id with all fields the API shows.

| Property | Value |
|---|---|
| MCP tool | `journal_entry_read` |
| Right | account.group_account_invoice |
| Type | reading |
| Operation | `journal_entry.read` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
