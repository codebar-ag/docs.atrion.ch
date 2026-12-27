---
description: "atrion API lease_guarantee_create (POST /lease_guarantees): Creates a guarantee of a lease."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_create

`POST /api/atrion/v1/lease_guarantees`

Creates a guarantee of a lease. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `lease_guarantee_create` |
| Right | atrion User |
| Type | writing |
| Operation | `lease_guarantee.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `guarantor` | object | yes | Who guarantees: exactly one of party (an existing one by id or the data of a new one) and contact, which stands for its own party. Neither the tenant nor a jointly liable member of it. |
| `guarantor.contact` | object |  | An existing contact (id) or the data of a new one. |
| `guarantor.contact.id` | uuid |  | Id of an existing contact; leave out to create one. |
| `guarantor.contact.name` | string |  | Name of a company, or the full name of a person. |
| `guarantor.contact.first_name` | string |  | First name of a person. |
| `guarantor.contact.last_name` | string |  | Last name of a person. |
| `guarantor.contact.is_company` | boolean |  | True for a company. |
| `guarantor.contact.gender` | Value: id or code (`male`, `female`, `other`) |  | Gender of a person: id or code. |
| `guarantor.contact.lang` | string |  | Correspondence language, e.g. de_CH. |
| `guarantor.contact.street` | string |  | Street. |
| `guarantor.contact.house_number` | string |  | House number. |
| `guarantor.contact.zip` | string |  | Postcode. |
| `guarantor.contact.city` | string |  | Place. |
| `guarantor.contact.allow_duplicate` | boolean |  | Create even if a contact with the same name exists. |
| `guarantor.party` | object |  | An existing party (id) or the data of a new one. |
| `guarantor.party.id` | uuid |  | Id of an existing party; leave out to create one. |
| `guarantor.party.type` | Value: id or code (`individual`, `company`, `community`) |  | Kind of a new party: id or code. |
| `guarantor.party.subtype` | Value: id or code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Kind of a new community: id or code. |
| `guarantor.party.name` | string |  | Name; for a community composed from the members when left out. |
| `guarantor.party.contact_id` | Value: id or code |  | For type individual or company: the existing contact. |
| `guarantor.party.lang` | string |  | Correspondence language, e.g. de_CH. |
| `guarantor.party.members` | List of object |  | Members of a new community. |
| `guarantor.party.allow_duplicate` | boolean |  | Create even if a community with the same members exists. |
| `lease` | Value: id or code | yes | Lease: its id. |
| `amount` | number |  | Up to which amount in CHF; 0 when no amount is agreed. |
| `date_start` | date |  | First day; default the start of the lease. |
| `date_end` | date |  | Last day; null while open. |
| `note` | string |  | Note. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
