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
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `active_only` | boolean |  | Only entries that are not deleted. |
| `query` | string | yes | Name (at least three characters, the start of the name) or UID (CHE-123.456.789). |
