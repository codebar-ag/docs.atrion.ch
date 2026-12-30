---
description: "atrion API contact_move (POST /contacts/{id}/move): Moves a contact to a new main address from a date on."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_move

`POST /api/atrion/v1/contacts/{id}/move`

Moves a contact to a new main address from a date on. The old main address stays as an ended address, so the history is kept.

| Property | Value |
|---|---|
| MCP tool | `contact_move` |
| Right | atrion User |
| Type | writing |
| Operation | `contact.move` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `canton` | Value: id or code |  | Canton: its id or its code, e.g. ZH. |
| `care_of` | string |  | c/o. |
| `city` | string | yes | Place. |
| `country` | Value: id or code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `date` | date |  | Day of the move; default today. The old main address ends the day before. |
| `house_number` | string |  | House number. |
| `house_number_suffix` | string |  | Suffix, for example a. |
| `po_box` | string |  | Number of the PO box. |
| `po_box_only` | boolean |  | True for a PO box without a number: the letter says only «PO box». With a number in po_box that one counts. |
| `street` | string |  | Street; it may only be missing with a PO box. |
| `street2` | string |  | Second address line. |
| `zip` | string | yes | Postcode. 4 digits in Switzerland and Liechtenstein, elsewhere at most 10 letters and digits besides spaces and hyphens. |
