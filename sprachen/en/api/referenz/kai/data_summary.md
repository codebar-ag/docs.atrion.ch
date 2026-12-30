---
description: "atrion API data_summary (POST /op/data.summary): Counts records and adds up amounts, in all and by group: vacant units by property, rents by mandate, leases …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_summary

`POST /api/atrion/v1/op/data.summary`

Counts records and adds up amounts, in all and by group: vacant units by property, rents by mandate, leases that end by month. Use it for every number over several records instead of counting or adding up a list. Only records the person sees.

| Property | Value |
|---|---|
| MCP tool | `data_summary` |
| Right | atrion User |
| Type | reading |
| Operation | `data.summary` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `at` | date |  | Key date, where the search of the resource has it; rent and target_rent take today without it. |
| `filter` | List of object |  | Conditions on fields, the same as those of the search of this resource. |
| `group_by` | List of string |  | Up to two fields; none: everything in one number. Allowed: mandate: group by type, state, management_unit, management_scope, vat_liable, date_start:month, date_start:year; property: group by mandate, type, ownership_form, canton, municipality, city, state, date_start:month, date_start:year, sum market_value, tax_value; building: group by mandate, property, canton, municipality, city, year_built, sum insurance_value, volume_m3; unit: group by mandate, property, building, type, usage, floor, rooms, occupancy_state, vacancy_reason, fit_out_standard, sum area_m2; occupancy: group by mandate, property, kind, vacancy_reason, counts_vacant, date_start:month, date_start:year, date_end:month, date_end:year; lease: group by mandate, property, type, state, date_start:month, date_start:year, date_end:month, date_end:year, date_fixed_end:month, date_fixed_end:year; rent: group by mandate, property, state, reason, sum net, charges, gross; target_rent: group by mandate, property, sum net, charges, gross; lease_deposit: group by mandate, property, type, state, institution, date_paid:month, date_paid:year, sum amount_agreed, amount_paid; lease_termination: group by terminated_by, kind, reason, date_received:month, date_received:year, date_end:month, date_end:year. |
| `limit` | integer |  | Groups at most, the largest first. |
| `resource` | string: `mandate`, `property`, `building`, `unit`, `occupancy`, `lease`, `rent`, `target_rent`, `lease_deposit`, `lease_termination` | yes | What to count. |
| `sums` | List of string |  | Fields to add up. |
