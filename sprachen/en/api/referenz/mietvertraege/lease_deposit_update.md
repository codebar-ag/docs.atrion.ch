---
description: "atrion API lease_deposit_update (PATCH /lease_deposits/{id}): Changes fields of a lease deposit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_update

`PATCH /api/atrion/v1/lease_deposits/{id}`

Changes fields of a lease deposit. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `lease_deposit_update` |
| Right | atrion User |
| Type | writing |
| Operation | `lease_deposit.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `account_number` | string |  | IBAN or account number; an IBAN is checked. |
| `amount_agreed` | number |  | Agreed amount in CHF, more than 0. For living space all deposits not yet released are together at most three gross rents of the covered leases (Art. 257e para. 2 OR); more is refused without over_limit_reason. Share certificates do not count. |
| `amount_paid` | number |  | Amount provided so far in CHF, at most the agreed one. Give a new payment with lease_deposit.pay. |
| `covered_leases` | List of Value: id or code |  | Leases linked to this one that the deposit covers too, e.g. that of the parking space: their ids. |
| `date_paid` | date |  | Day of the last payment, or of the guarantee; null when amount_paid was provided on a day nobody knows, e.g. for a deposit taken over. Give a new payment with lease_deposit.pay. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `institution` | Value: id or code |  | Bank or insurance, a party: its id. |
| `note` | string |  | Internal note. |
| `over_limit_reason` | string |  | Why the deposit is above the maximum for living space, e.g. held since an earlier agreement or taken over with the property. With it such a deposit is saved; each deposit added or changed above the maximum needs its own. Never for a new agreement. |
| `policy_number` | string |  | Number of the policy or the guarantee. |
| `reason` | string |  | Why the master data change. Required once the record is no longer a draft and one of these changes: amount_agreed, amount_paid, date_paid, type. Kept only with a change of one of them. |
| `type` | string: `cash`, `account`, `guarantee`, `insurance`, `share` |  | Kind: cash, account (deposit account), guarantee (bank guarantee), insurance (deposit insurance) or share (share certificate of a housing cooperative: capital of the cooperative, no security). Money or securities belong at a bank in the name of the tenant (Art. 257e para. 1 OR), also a cash deposit. |
