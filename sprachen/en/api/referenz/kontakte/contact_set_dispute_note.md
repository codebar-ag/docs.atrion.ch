---
description: "atrion API contact_set_dispute_note (POST /contacts/{id}/set_dispute_note): Marks data of a contact as disputed; null removes the mark."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_set_dispute_note

`POST /api/atrion/v1/contacts/{id}/set_dispute_note`

Marks data of a contact as disputed; null removes the mark. This is the dispute note of art. 32 par. 3 FADP, for data whose accuracy cannot be proved, or that must be kept although the person wants them erased.

| Property | Value |
|---|---|
| MCP tool | `contact_set_dispute_note` |
| Right | atrion_privacy.group_person_export |
| Type | writing |
| Operation | `contact.set_dispute_note` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `note` | string or null | yes | What the person disputes; null removes the mark. |
