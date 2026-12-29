---
description: "atrion API relation_update (PATCH /relations/{id}): Changes fields of a relation."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_update

`PATCH /api/atrion/v1/relations/{id}`

Changes fields of a relation. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `relation_update` |
| Right | atrion User |
| Type | writing |
| Operation | `relation.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `correspondence_to` | string: `person`, `representative`, `both` |  | Who gets the post of the contact: person, representative or both; default from the kind. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `note` | string |  | Note |
| `reference` | string |  | Basis, e.g. KESB decision of 12.02.2027 or power of attorney of 10.05.2024. |
| `scope` | string: `post`, `legal` |  | post (post only) or legal (represents legally); default from the kind. Information only. |
