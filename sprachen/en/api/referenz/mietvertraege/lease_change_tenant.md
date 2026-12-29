---
description: "atrion API lease_change_tenant (POST /leases/{id}/change_tenant): The active lease passes to another tenant party from a day on, e.g. from a couple to one …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_change_tenant

`POST /api/atrion/v1/leases/{id}/change_tenant`

The active lease passes to another tenant party from a day on, e.g. from a couple to one of them after a separation. The lease stays the same. Who joins or leaves a community changes the memberships of the party (membership.create, membership.end), not the lease.

| Property | Value |
|---|---|
| MCP tool | `lease_change_tenant` |
| Right | atrion User |
| Type | writing |
| Operation | `lease.change_tenant` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | date | yes | First day of the new tenant; the former one stays until the day before. |
| `linked_leases` | List of uuid |  | Linked leases that pass to the new tenant too: their ids; default all that still run. One left out keeps its tenant and is no longer linked. |
| `reason` | string | yes | Why the tenant changes, e.g. separation. |
| `tenant` | object | yes | The new tenant: exactly one of party (an existing one by id or the data of a new one) and contact. |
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
