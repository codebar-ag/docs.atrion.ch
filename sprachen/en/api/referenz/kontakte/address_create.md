---
description: "atrion API address_create (POST /addresses): Creates an address."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_create

`POST /api/atrion/v1/addresses`

Creates an address. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `address_create` |
| Right | atrion User |
| Type | writing |
| Operation | `address.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `address_block_manual` | boolean |  | Keep the address block as typed; it is no longer generated. |
| `canton` | Value: id or code |  | State |
| `care_of` | string |  | c/o |
| `city` | string |  | City |
| `contact` | Value: id or code | yes | Contact or address contact of the party the address belongs to. |
| `country` | Value: id or code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `date_end` | date |  | Valid until |
| `date_start` | date |  | Valid from |
| `house_number` | string |  | House |
| `house_number_suffix` | string |  | For example a in 12a. |
| `import_internal_key` | string |  | Internal import key |
| `import_reference` | string |  | Import reference |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Import source |
| `name` | string |  | Recipient name if different. |
| `po_box` | string |  | Number of the PO box. |
| `po_box_only` | boolean |  | True for a PO box without a number: the letter says only «PO box». With a number in po_box that one counts. |
| `reported_date` | date |  | When the change of address was reported. |
| `street` | string |  | Street Name |
| `street2` | string |  | Street2 |
| `type` | Value: id or code (`correspondence`, `invoice`, `delivery`, `payout`, `other`) | yes | Kept in Odoo's own field type, which Odoo uses for invoice and delivery addresses. |
| `zip` | string |  | Postcode. 4 digits in Switzerland and Liechtenstein, elsewhere at most 10 letters and digits besides spaces and hyphens. |
