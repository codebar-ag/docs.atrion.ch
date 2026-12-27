---
description: "atrion API inbox_entry_read (GET /inbox_entries/{id}): Reads one inbox entry by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_read

`GET /api/atrion/v1/inbox_entries/{id}`

Reads one inbox entry by its id with all fields the API shows.

| Property | Value |
|---|---|
| MCP tool | `inbox_entry_read` |
| Right | atrion_inbox.group_inbox |
| Type | reading |
| Operation | `inbox_entry.read` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
