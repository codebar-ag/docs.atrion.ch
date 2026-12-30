---
description: "atrion API rent_create (POST /rents): Creates a rent."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_create

`POST /api/atrion/v1/rents`

Creates a rent. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `rent_create` |
| Right | atrion User |
| Type | writing |
| Operation | `rent.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `ancillary_costs` | List of object |  | The complete list of ancillary costs the lease names, each one once. Only these can be charged. Where the lease has one flat rate for everything and names nothing, all_costs with flat_rate stands for it. |
| `components` | List of object |  | The complete list of components, each one once. |
| `cost_date` | date |  | Cost level: up to this day the rent covers higher costs. Left out for the first rent: the one of the day of the lease; for a later rent: that of the rent before. Never proposed for an imported rent. |
| `cost_date_possible` | date |  | Cost level that would be possible, where it differs. |
| `date_start` | date |  | First day; default today, for the first rent the start of the lease. The rent before ends the day before. |
| `due_months` | List of integer |  | Months the rent is due, e.g. 1, 4, 7 and 10 for every quarter; null: every month. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `index_base_month` | date |  | Month whose index is 100 points. Left out: the base the Federal Statistical Office published the index of that month on. |
| `index_base_month_possible` | date |  | Base of the index that would be possible; left out as index_base_month. |
| `index_month` | date |  | Month of the consumer price index the rent is based on: any day of it, given back as the first. Left out for the first rent: the one of the day of the lease; for a later rent: that of the rent before. Never proposed for an imported rent. |
| `index_month_possible` | date |  | Month of the index that would be possible, where it differs. |
| `index_value` | number |  | Index of that month on that base; left out: from the register (price_index.search). 0: not known. |
| `index_value_possible` | number |  | Index that would be possible; left out as index_value. 0: the same. |
| `is_contested` | boolean |  | Whether the tenant contests this rent. |
| `is_step` | boolean |  | Whether the lease itself fixes this rent in advance (stepped rent). True for a further rent entered while the lease is a draft, unless given. |
| `lease` | Value: id or code | yes | Lease: its id. |
| `note` | string |  | Note. |
| `reason` | string: `initial`, `adjustment`, `correction` |  | Why this rent holds: initial, adjustment or correction; proposed when left out. |
| `reference_rate` | number |  | Mortgage reference interest rate in percent the rent is based on, e.g. 1.25; 0: not known. Left out for the first rent: the one of the day of the lease; for a later rent: that of the rent before. Never proposed for an imported rent. |
| `reference_rate_possible` | number |  | Reference interest rate that would be possible, where it differs; 0: the same. |
| `reservation` | string |  | What the landlord reserves, in francs or in percent of the rent (Art. 18 VMWG). |
