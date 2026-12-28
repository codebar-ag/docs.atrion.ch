---
description: "atrion API contact_anonymise (POST /contacts/{id}/anonymise): Erases the personal data of a contact for good (art."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_anonymise

`POST /api/atrion/v1/contacts/{id}/anonymise`

Erases the personal data of a contact for good (art. 32 FADP): name, addresses, communication, bank accounts and history are emptied and the contact is archived. Refused while a use runs or a retention lasts. Only for people with the right atrion Administrator, and only once it is switched on in the settings.

| Property | Value |
|---|---|
| MCP tool | `contact_anonymise` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `contact.anonymise` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `number` | string | yes | The number of the contact, to confirm: it cannot be undone. |
| `request` | uuid | yes | The request of the person for erasure, with a verified identity. |
