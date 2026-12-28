---
description: "atrion API journal_item_read (GET /journal_items/{id}): Reads one journal item by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_item_read

`GET /api/atrion/v1/journal_items/{id}`

Reads one journal item by its id with all fields the API shows.

| Property | Value |
|---|---|
| MCP tool | `journal_item_read` |
| Right | account.group_account_invoice |
| Type | reading |
| Operation | `journal_item.read` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
