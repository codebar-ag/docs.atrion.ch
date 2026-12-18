---
description: "atrion API unit_create (POST /units): Creates a unit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_create

`POST /api/atrion/v1/units`

Creates a unit. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `unit_create` |
| Right | atrion User |
| Type | writing |
| Operation | `unit.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `admin_number` | string |  | Administrative dwelling number (GWR). |
| `ancillary_rooms` | string |  | Ancillary rooms, e.g. cellar 12. |
| `area_m2` | number |  | Lettable area in m². |
| `building` | Value: id or code |  | Building of the unit: its id. Required except for outdoor unit types; when the property has exactly one building, it is taken. |
| `ewid` | integer |  | Federal dwelling id (GWR), 1 to 999, unique in the building; only for unit types with EWID. |
| `floor` | Value: id or code (`ug3`, `ug2`, `ug1`, `eg`, `og1`, `og2`, `og3`, `og4`, `og5`, `og6`, `og7`, `og8`, `og9`, `og10`, `og11`, `og12`, `og13`, `og14`, `og15`, `og16`, `og17`, `og18`, `og19`, `og20`, `og21`, `og22`, `og23`, `og24`, `og25`, `og26`, `og27`, `og28`, `og29`, `og30`, `dg`, `ag`) |  | Floor: id or code of atrion.master.floor, e.g. og2. |
| `import_date` | date-time |  | Imported on |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `lease_name` | string |  | Name in the lease; default the name. |
| `name` | string |  | Name; proposed from type, rooms, floor and position when left out. |
| `number` | string |  | Unit number, unique in the property, e.g. 101; the next free number when left out. |
| `oto_id` | string |  | Id of the fibre outlet (OTO). |
| `physical_number` | string |  | Physical dwelling number (GWR). |
| `position` | string |  | Position on the floor, e.g. left. |
| `property` | Value: id or code | yes | Property the unit belongs to: its id. Stays with the unit. |
| `room_height` | number |  | Room height in m. |
| `rooms` | number |  | Rooms in steps of 0.5, e.g. 3.5. |
| `shared_use` | string |  | Shared use, e.g. garden. |
| `type` | Value: id or code (`apartment`, `house`, `studio`, `office`, `retail`, `commercial`, `storage`, `hobby`, `ancillary`, `garage_space`, `garage`, `outdoor_parking`, `motorbike`, `other`) | yes | Unit type: id or code of atrion.master.unit.type. |
| `usage` | Value: id or code (`residential`, `commercial`, `mixed`) |  | Usage: id or code of atrion.master.unit.usage; default from the unit type. |
| `vacancy_reason` | Value: id or code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) |  | Reason of the vacancy today; on create the reason of the first vacancy: id or code of atrion.master.vacancy.reason, default vacant (first_letting for a new building). |
| `value_quota` | number |  | Value quota in per mille (condominium). |
