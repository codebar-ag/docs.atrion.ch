---
description: "atrion API rent_correct (POST /rents/{id}/correct): Corrects a rent captured wrongly or still provisional."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_correct

`POST /api/atrion/v1/rents/{id}/correct`

Corrects a rent captured wrongly or still provisional. For a new rent from a day use rent.create.

| Property | Value |
|---|---|
| MCP tool | `rent_correct` |
| Right | atrion User |
| Type | writing |
| Operation | `rent.correct` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_start` | date |  | Corrected first day; the rent before ends the day before. |
| `components` | List of object |  | The complete list of components, each one once. |
| `ancillary_costs` | List of object |  | The complete list of ancillary costs the lease names, each one once. Only these can be charged. |
| `due_months` | string or null |  | Months the rent is due, e.g. 1, 4, 7, 10 for every quarter; null: every month. |
| `reason` | string: `initial`, `adjustment`, `correction` |  | Why this rent holds: initial, adjustment or correction. |
| `is_step` | boolean |  | Whether the lease itself fixes this rent in advance (stepped rent). |
| `is_contested` | boolean |  | Whether the tenant contests this rent. |
| `note` | string or null |  | Corrected note; null removes it. |
| `reference_rate` | number or null |  | Mortgage reference interest rate in percent the rent is based on, e.g. 1.25; 0: not known. Left out for the first rent: the one of the day of the lease; for a later rent: that of the rent before. Never proposed for an imported rent. |
| `index_month` | date or null |  | Month of the consumer price index the rent is based on: any day of it, given back as the first. Left out for the first rent: the one of the day of the lease; for a later rent: that of the rent before. Never proposed for an imported rent. |
| `index_base_month` | date or null |  | Month whose index is 100 points. Left out: the base the Federal Statistical Office published the index of that month on. |
| `index_value` | number or null |  | Index of that month on that base; left out: from the register (price_index.search). 0: not known. |
| `cost_date` | date or null |  | Cost level: up to this day the rent covers higher costs. Left out for the first rent: the one of the day of the lease; for a later rent: that of the rent before. Never proposed for an imported rent. |
| `reference_rate_possible` | number or null |  | Reference interest rate that would be possible, where it differs; 0: the same. |
| `index_month_possible` | date or null |  | Month of the index that would be possible, where it differs. |
| `index_base_month_possible` | date or null |  | Base of the index that would be possible; left out as index_base_month. |
| `index_value_possible` | number or null |  | Index that would be possible; left out as index_value. 0: the same. |
| `cost_date_possible` | date or null |  | Cost level that would be possible, where it differs. |
| `reservation` | string or null |  | What the landlord reserves, in francs or in percent of the rent (Art. 18 VMWG). |
| `correction_note` | string |  | Why it is corrected; required for a definitive rent. |
