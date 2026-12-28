---
description: "atrion API lease_termination_proposal (POST /leases/{id}/termination_proposal): What a termination of a lease needs before it is recorded: the next possible …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_termination_proposal

`POST /api/atrion/v1/leases/{id}/termination_proposal`

What a termination of a lease needs before it is recorded: the next possible end from the day of receipt, the notice period, the termination dates and the minimum term, what the law asks for, and the linked leases that should end with it. Saves nothing.

| Property | Value |
|---|---|
| MCP tool | `lease_termination_proposal` |
| Right | atrion User |
| Type | reading |
| Operation | `lease.termination_proposal` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_received` | date |  | Day it arrived; by mutual agreement the day of the agreement. |
| `date_received_partner` | date |  | Family home terminated by the landlord: day it arrived at the spouse or partner (Art. 266n OR). |
| `date_sent` | date |  | Day it was sent; the notice period counts from it while date_received is open. |
| `terminated_by` | string: `tenant`, `landlord`, `mutual`, `unknown` | yes | Who terminates. unknown only when the lease has already ended. |
