---
description: "atrion API zefix_search (POST /op/zefix.search): Searches ZEFIX, the central business name index of the Swiss commercial registers, by name or UID."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# zefix_search

`POST /api/atrion/v1/op/zefix.search`

Searches ZEFIX, the central business name index of the Swiss commercial registers, by name or UID. Uses the access set in atrion; changes nothing. To update a company from an entry use contact.update_from_zefix.

| Property | Value |
|---|---|
| MCP tool | `zefix_search` |
| Right | atrion User |
| Type | reading |
| Operation | `zefix.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `active_only` | boolean |  | Only entries that are not deleted. |
| `query` | string | yes | Name (at least three characters, the start of the name) or UID (CHE-123.456.789). |
