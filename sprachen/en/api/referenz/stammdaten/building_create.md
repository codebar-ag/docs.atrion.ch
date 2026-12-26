---
description: "atrion API building_create (POST /buildings): Creates a building."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_create

`POST /api/atrion/v1/buildings`

Creates a building. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `building_create` |
| Right | atrion User |
| Type | writing |
| Operation | `building.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `property` | Value: id or code | yes | Property the building belongs to: its id. Moves only while the property is in draft. |
| `name` | string |  | Name of the building; «street number» when left out. |
| `street` | string |  | Street; from the property when left out. |
| `house_number` | string |  | House number; from the property when left out. |
| `house_number_suffix` | string |  | Suffix of the house number, e.g. a in 12a; from the property when left out. |
| `zip` | string |  | Postcode; from the property when left out. |
| `city` | string |  | Place; from the property when left out, for Switzerland the official locality. |
| `country` | Value: id or code |  | Country: id or ISO code; from the property when left out. |
| `egid` | integer |  | Federal building id (GWR), 1 to 999 999 999; unique. |
| `group` | string |  | Estate or block the building belongs to. |
| `year_built` | integer |  | Year built. |
| `year_renovated` | integer |  | Year of the last renovation. |
| `floors_above` | integer |  | Floors above ground. |
| `floors_below` | integer |  | Floors below ground. |
| `insurance_value` | number |  | Building insurance value in the currency of the mandate. |
| `insurance_value_date` | date |  | Day the insurance value applies from. |
| `volume_m3` | number |  | Volume in m³ (SIA 416). |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
