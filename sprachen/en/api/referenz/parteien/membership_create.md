---
description: "atrion API membership_create (POST /memberships): Creates a membership."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_create

`POST /api/atrion/v1/memberships`

Creates a membership. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `membership_create` |
| Right | atrion User |
| Type | writing |
| Operation | `membership.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `contact` | Value: id or code | yes | Member |
| `date_start` | date |  | Member from; default today, null: nobody knows since when. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `party` | Value: id or code | yes | Party |
| `role` | Value: id or code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Role: id or code of atrion.master.membership.role; default member. |
| `share` | object or null |  | Share as a fraction as in the land register, e.g. 1/3 or 50/1000; at most the whole, 1/1. |
