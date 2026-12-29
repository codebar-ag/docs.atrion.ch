---
description: "atrion API lease_tenancy_correct (POST /lease_tenancies/{id}/correct): Corrects a tenant of a lease captured wrongly, with a required note, also in the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_tenancy_correct

`POST /api/atrion/v1/lease_tenancies/{id}/correct`

Corrects a tenant of a lease captured wrongly, with a required note, also in the linked leases. For another tenant from a day on use lease.change_tenant.

| Property | Value |
|---|---|
| MCP tool | `lease_tenancy_correct` |
| Right | atrion User |
| Type | writing |
| Operation | `lease_tenancy.correct` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `correction_note` | string | yes | Why it is corrected. |
| `date_start` | date |  | Corrected first day; not for the first tenant, who starts with the lease. |
| `reason` | string or null |  | Corrected reason; null removes it. |
| `tenant` | object |  | The right tenant, given as for lease.change_tenant. |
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
