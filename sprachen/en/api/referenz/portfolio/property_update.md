---
description: "atrion API property_update (PATCH /properties/{id}): Changes fields of a property."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_update

`PATCH /api/atrion/v1/properties/{id}`

Changes fields of a property. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `property_update` |
| Right | atrion User |
| Type | writing |
| Operation | `property.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string |  | Place; for Switzerland the official locality of the postcode. |
| `country` | Value: id or code |  | Country: id or ISO code; default Switzerland. |
| `date_start` | date |  | Start of management; default today. |
| `egrid` | string |  | Federal land register id of the plot (EGRID): CH and 12 digits; unique. |
| `house_number` | string |  | House number. |
| `house_number_suffix` | string |  | Suffix of the house number, e.g. a in 12a. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `lease_notice_dates` | List of string |  | Customary termination dates of the place as MM-DD, e.g. 03-31 and 09-30; proposed for new leases instead of the dates of the lease type; null without any. |
| `mandate` | Value: id or code |  | Mandate the property belongs to: its id. Changes only in draft. |
| `market_value` | number |  | Market value in the currency of the mandate. |
| `mortgages` | List of object |  | Mortgages to add or change: with id changed, without id added; none is removed, a repaid mortgage gets date_end. |
| `name` | string |  | Name of the property; «street number» when left out. |
| `note` | string |  | Description (HTML). |
| `number` | string |  | Property number, unique in the whole instance, e.g. 12; proposed from the sequence when left out. No «/», which separates property and unit (12/101). |
| `ownership_form` | Value: id or code (`sole`, `co`, `joint`, `condominium`, `building_right`) |  | Form of ownership of the ZGB: id or code of atrion.master.ownership.form (sole, co, joint, condominium, building_right). Proposed from today's owners and the mandate type when left out; set to null to have it proposed again. |
| `reason` | string |  | Why the master data change. Required once the record is no longer a draft and one of these changes: city, country, date_start, egrid, house_number, house_number_suffix, mandate, name, number, street, type, vat_option_art22, vat_option_end, vat_option_full, vat_option_start, zip. Kept only with a change of one of them. |
| `street` | string |  | Street. |
| `tax_value` | number |  | Tax value in the currency of the mandate. |
| `type` | Value: id or code (`residential`, `commercial`, `mixed`, `parking`, `land`) |  | Kind of property: id or code of atrion.master.property.type. |
| `vat_option_art22` | boolean |  | Genuine option under art. 22 VAT Act («echt optiert» in Rimo R5); needs vat_option_start. |
| `vat_option_end` | date |  | Opted for VAT until this day; empty while it lasts. |
| `vat_option_full` | boolean |  | The option covers the whole property: input tax share 100 %; needs vat_option_start. |
| `vat_option_start` | date |  | Opted for VAT from this day (art. 22 VAT Act). |
| `zip` | string |  | Postcode. 4 digits in Switzerland and Liechtenstein, elsewhere at most 10 letters and digits besides spaces and hyphens. |
