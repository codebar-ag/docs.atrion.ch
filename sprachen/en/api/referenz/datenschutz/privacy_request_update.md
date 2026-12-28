---
description: "atrion API privacy_request_update (PATCH /privacy_requests/{id}): Changes fields of a privacy request."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_update

`PATCH /api/atrion/v1/privacy_requests/{id}`

Changes fields of a privacy request. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `privacy_request_update` |
| Right | atrion_privacy.group_person_export |
| Type | writing |
| Operation | `privacy_request.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `contact` | Value: id or code |  | The contact who asks, a person or a company. |
| `date_due` | date |  | 30 days after the receipt; later only when the person was told so. |
| `date_received` | date |  | Received on |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `kind` | string: `access`, `rectification`, `erasure` |  | What the person asks for: information, or the correction or erasure of data. |
| `note` | string |  | Note |
| `reason` | string |  | Why the master data change. Required once the record is no longer a draft and one of these changes: contact, date_received, kind. Kept only with a change of one of them. |
| `responsible` | Value: id or code |  | Gets the due activity. |
