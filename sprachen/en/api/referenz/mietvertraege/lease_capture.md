---
description: "atrion API lease_capture (POST /op/lease.capture): Enters a lease in one go: one lease per unit, linked with the first one, with its first rent, VAT option …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_capture

`POST /api/atrion/v1/op/lease.capture`

Enters a lease in one go: one lease per unit, linked with the first one, with its first rent, VAT option and guarantees, their tenant and the deposit. All or none is saved; dry_run only checks and returns all errors, each with its place, e.g. leases[1].date_start. A unit that is let at the start is refused with the lease that lets it. Given the ids of leases in draft, it continues them: fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `lease_capture` |
| Right | atrion User |
| Type | writing |
| Operation | `lease.capture` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `activate` | boolean |  | Activate the leases at once; false: they stay in draft. |
| `deposit` | object |  | The deposit, with the fields of lease_deposit.create; a new one needs type and amount_agreed. It stands at the first lease; when that has one not yet released, it is changed and what is left out stays as it is. |
| `deposit.account_number` | string |  | IBAN or account number; an IBAN is checked. |
| `deposit.amount_agreed` | number |  | Agreed amount in CHF, more than 0. For living space all deposits not yet released are together at most three gross rents of the covered leases (Art. 257e para. 2 OR); more is refused without over_limit_reason. Share certificates do not count. |
| `deposit.amount_paid` | number |  | Amount provided so far in CHF, at most the agreed one. Give a new payment with lease_deposit.pay. |
| `deposit.covers_linked` | boolean |  | Whether it covers the other leases given here too; default true for a new deposit. |
| `deposit.date_paid` | date |  | Day of the last payment, or of the guarantee; null when amount_paid was provided on a day nobody knows, e.g. for a deposit taken over. Give a new payment with lease_deposit.pay. |
| `deposit.import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `deposit.import_reference` | string |  | Number users saw in the legacy system. |
| `deposit.import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `deposit.institution` | Value: id or code |  | Bank or insurance, a party: its id. |
| `deposit.note` | string |  | Internal note. |
| `deposit.over_limit_reason` | string |  | Why the deposit is above the maximum for living space, e.g. held since an earlier agreement or taken over with the property. With it such a deposit is saved; each deposit added or changed above the maximum needs its own. Never for a new agreement. |
| `deposit.policy_number` | string |  | Number of the policy or the guarantee. |
| `deposit.reason` | string |  | Why the master data change. Required once the record is no longer a draft and one of these changes: amount_agreed, amount_paid, date_paid, type. Kept only with a change of one of them. |
| `deposit.type` | string: `cash`, `account`, `guarantee`, `insurance`, `share` |  | Kind: cash, account (deposit account), guarantee (bank guarantee), insurance (deposit insurance) or share (share certificate of a housing cooperative: capital of the cooperative, no security). Money or securities belong at a bank in the name of the tenant (Art. 257e para. 1 OR), also a cash deposit. |
| `leases` | List of object | yes | The leases, one per unit: first the main lease, e.g. of the flat, then those that go with it, e.g. of the parking space. |
| `tenant` | object |  | The one tenant of all these leases: exactly one of party, contact and contacts. Can be left out while they are in draft. |
| `tenant.community_type` | Value: id or code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Kind of the community of several contacts: id or code, e.g. couple, cohabitation or flatshare. |
| `tenant.contact` | object |  | An existing contact (id) or the data of a new one. |
| `tenant.contact.allow_duplicate` | boolean |  | Create even if a contact with the same name exists. |
| `tenant.contact.city` | string |  | Place. |
| `tenant.contact.first_name` | string |  | First name of a person. |
| `tenant.contact.gender` | Value: id or code (`male`, `female`, `other`) |  | Gender of a person: id or code. |
| `tenant.contact.house_number` | string |  | House number. |
| `tenant.contact.id` | uuid |  | Id of an existing contact; leave out to create one. |
| `tenant.contact.is_company` | boolean |  | True for a company. |
| `tenant.contact.lang` | string |  | Correspondence language, e.g. de_CH. |
| `tenant.contact.last_name` | string |  | Last name of a person. |
| `tenant.contact.name` | string |  | Name of a company, or the full name of a person. |
| `tenant.contact.street` | string |  | Street. |
| `tenant.contact.zip` | string |  | Postcode. 4 digits in Switzerland and Liechtenstein, elsewhere at most 10 letters and digits besides spaces and hyphens. |
| `tenant.contacts` | List of object |  | The people who rent together, existing or new. One stands for itself; two or more become a community of the kind community_type, or the one they already form. |
| `tenant.party` | object |  | An existing party (id) or the data of a new one. |
| `tenant.party.allow_duplicate` | boolean |  | Create even if a community with the same members exists. |
| `tenant.party.community_type` | Value: id or code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Kind of a new community: id or code. |
| `tenant.party.contact` | Value: id or code |  | For type individual or company: the existing contact. |
| `tenant.party.date_start` | date or null |  | For type individual or company: the day from which it is its own member; null, also the default: nobody knows, it holds for every day. |
| `tenant.party.id` | uuid |  | Id of an existing party; leave out to create one. |
| `tenant.party.lang` | string |  | Correspondence language, e.g. de_CH. |
| `tenant.party.members` | List of object |  | Members of a new community. |
| `tenant.party.name` | string |  | Name; for a community composed from the members when left out. |
| `tenant.party.type` | Value: id or code (`individual`, `company`, `community`) |  | Kind of a new party: id or code. |
