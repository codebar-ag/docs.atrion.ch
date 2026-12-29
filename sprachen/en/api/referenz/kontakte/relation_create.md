---
description: "atrion API relation_create (POST /relations): Creates a relation."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_create

`POST /api/atrion/v1/relations`

Creates a relation. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `relation_create` |
| Right | atrion User |
| Type | writing |
| Operation | `relation.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `contact` | Value: id or code | yes | The represented contact, e.g. the person under deputyship: its id. |
| `correspondence_to` | string: `person`, `representative`, `both` |  | Who gets the post of the contact: person, representative or both; default from the kind. |
| `date_start` | date |  | Since; default today. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `note` | string |  | Note |
| `reference` | string |  | Basis, e.g. KESB decision of 12.02.2027 or power of attorney of 10.05.2024. |
| `related_contact` | Value: id or code | yes | The representative, e.g. the deputy: its id. |
| `relation_type` | Value: id or code (`deputy`, `guardian`, `parents`, `attorney`, `executor`, `spouse`, `registered_partner`, `life_partner`) | yes | Kind: id or code of atrion.master.relation.type, e.g. deputy. |
| `scope` | string: `post`, `legal` |  | post (post only) or legal (represents legally); default from the kind. Information only. |
