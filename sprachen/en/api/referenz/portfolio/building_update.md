---
description: "atrion API building_update (PATCH /buildings/{id}): Changes fields of a building."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_update

`PATCH /api/atrion/v1/buildings/{id}`

Changes fields of a building. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `building_update` |
| Right | atrion User |
| Type | writing |
| Operation | `building.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string |  | Place; from the property when left out, for Switzerland the official locality. |
| `country` | Value: id or code |  | Country: id or ISO code; from the property when left out. |
| `egid` | integer |  | Federal building id (GWR), 1 to 999 999 999; unique. |
| `floors_above` | integer |  | Floors above ground. |
| `floors_below` | integer |  | Floors below ground. |
| `group` | string |  | Estate or block the building belongs to. |
| `house_number` | string |  | House number; from the property when left out. |
| `house_number_suffix` | string |  | Suffix of the house number, e.g. a in 12a; from the property when left out. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `insurance_value` | number |  | Building insurance value in the currency of the mandate. |
| `insurance_value_date` | date |  | Day the insurance value applies from. |
| `name` | string |  | Name of the building; «street number» when left out. |
| `note` | string |  | Internal note; never in the lease or in a letter. |
| `property` | Value: id or code |  | Property the building belongs to: its id. Moves only while the property is in draft. |
| `reason` | string |  | Why the master data change. Required once the record is no longer a draft and one of these changes: city, country, egid, house_number, house_number_suffix, property, street, zip. Kept only with a change of one of them. |
| `street` | string |  | Street; from the property when left out. |
| `volume_m3` | number |  | Volume in m³ (SIA 416). |
| `year_built` | integer |  | Year built. |
| `year_renovated` | integer |  | Year of the last renovation. |
| `zip` | string |  | Postcode; from the property when left out. 4 digits in Switzerland and Liechtenstein, elsewhere at most 10 letters and digits besides spaces and hyphens. |
