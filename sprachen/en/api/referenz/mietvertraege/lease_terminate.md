---
description: "atrion API lease_terminate (POST /leases/{id}/terminate): Terminates an active lease, with the linked leases given, all or none: its tenant and the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_terminate

`POST /api/atrion/v1/leases/{id}/terminate`

Terminates an active lease, with the linked leases given, all or none: its tenant and the occupancy of the unit end on date_end. A lease in draft whose date_end is in the past is activated and terminated in one step: it occupies the unit only from date_start to date_end, so it can be recorded although the unit is let again since; what lease.activate requires is required too. Who terminated, day of receipt, official form and consent can be not known or left out only when date_end is in the past, with a justification. See termination_hint of the answer for linked leases that go on alone. Undo it with lease.withdraw_termination.

| Property | Value |
|---|---|
| MCP tool | `lease_terminate` |
| Right | atrion User |
| Type | writing |
| Operation | `lease.terminate` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_end` | date | yes | Last day of the lease. |
| `date_received` | date |  | Day it arrived; by mutual agreement the day of the agreement. |
| `date_received_partner` | date |  | Family home terminated by the landlord: day it arrived at the spouse or partner (Art. 266n OR). |
| `date_sent` | date |  | Day it was sent; the notice period counts from it while date_received is open. |
| `justification` | string |  | Why the lease ends on another day than an ordinary one, or why details of a termination in the past are not known; required then. |
| `kind` | string: `ordinary`, `extraordinary`, `early_return` |  | Kind of termination. |
| `linked_leases` | List of uuid |  | Linked leases that end on the same day; none when left out. lease.termination_proposal names them. |
| `official_form` | string: `yes`, `no`, `unknown` |  | Whether the landlord used the official form of the canton (dwellings, business premises and what is linked to them). no is refused, the termination would be void. |
| `partner_consent` | string: `yes`, `no`, `unknown` |  | Family home terminated by the tenant: whether the spouse or partner consents. no is refused. |
| `reason` | Value: id or code (`relocation`, `dwelling_too_small`, `dwelling_too_large`, `rent_too_high`, `home_purchase`, `separation`, `care_home`, `death`, `defects`, `business_closed`, `own_use`, `renovation`, `sale`, `payment_default`, `breach_of_duty`, `important_reason`, `bankruptcy`, `other`, `unknown`) | yes | Reason: id or code of atrion.master.lease.termination.reason. |
| `terminated_by` | string: `tenant`, `landlord`, `mutual`, `unknown` | yes | Who terminates. unknown only when the lease has already ended. |
