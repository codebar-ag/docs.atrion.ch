---
description: "atrion API lease_deposit_create (POST /lease_deposits): Creates a lease deposit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_create

`POST /api/atrion/v1/lease_deposits`

Creates a lease deposit. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `lease_deposit_create` |
| Right | atrion User |
| Type | writing |
| Operation | `lease_deposit.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `lease` | Value: id or code | yes | Lease: its id. The deposit stands at the main lease, never at a lease linked to it. |
| `covered_leases` | List of Value: id or code |  | Leases linked to this one that the deposit covers too, e.g. that of the parking space: their ids. |
| `type` | string: `cash`, `account`, `guarantee`, `insurance`, `share` | yes | Kind: cash, account (deposit account), guarantee (bank guarantee), insurance (deposit insurance) or share (share certificate of a housing cooperative: capital of the cooperative, no security). Money or securities belong at a bank in the name of the tenant (Art. 257e para. 1 OR), also a cash deposit. |
| `amount_agreed` | number | yes | Agreed amount in CHF, more than 0. For living space all deposits not yet released are together at most three gross rents of the covered leases (Art. 257e para. 2 OR); more is refused. Share certificates do not count. |
| `date_paid` | date |  | Day of the last payment, or of the guarantee. Give a new payment with lease_deposit.pay. |
| `amount_paid` | number |  | Amount provided so far in CHF, at most the agreed one. Give a new payment with lease_deposit.pay. |
| `institution` | Value: id or code |  | Bank or insurance, a party: its id. |
| `account_number` | string |  | IBAN or account number; an IBAN is checked. |
| `policy_number` | string |  | Number of the policy or the guarantee. |
| `note` | string |  | Internal note. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
