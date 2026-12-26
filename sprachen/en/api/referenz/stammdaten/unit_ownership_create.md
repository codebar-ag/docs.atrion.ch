---
description: "atrion API unit_ownership_create (POST /unit_ownerships): Creates an owner of a unit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_create

`POST /api/atrion/v1/unit_ownerships`

Creates an owner of a unit. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `unit_ownership_create` |
| Right | atrion User |
| Type | writing |
| Operation | `unit_ownership.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `owner` | object | yes | Who owns: exactly one of party (an existing one by id or the data of a new person, company or community) and contact, which stands for its own person or company party (found or created). |
| `owner.contact` | object |  | An existing contact (id) or the data of a new one. |
| `owner.contact.id` | uuid |  | Id of an existing contact; leave out to create one. |
| `owner.contact.name` | string |  | Name of a company, or the full name of a person. |
| `owner.contact.first_name` | string |  | First name of a person. |
| `owner.contact.last_name` | string |  | Last name of a person. |
| `owner.contact.is_company` | boolean |  | True for a company. |
| `owner.contact.gender` | Value: id or code (`male`, `female`, `other`) |  | Gender of a person: id or code. |
| `owner.contact.lang` | string |  | Correspondence language, e.g. de_CH. |
| `owner.contact.street` | string |  | Street. |
| `owner.contact.house_number` | string |  | House number. |
| `owner.contact.zip` | string |  | Postcode. |
| `owner.contact.city` | string |  | Place. |
| `owner.contact.allow_duplicate` | boolean |  | Create even if a contact with the same name exists. |
| `owner.party` | object |  | An existing party (id) or the data of a new one. |
| `owner.party.id` | uuid |  | Id of an existing party; leave out to create one. |
| `owner.party.type` | Value: id or code (`individual`, `company`, `community`) |  | Kind of a new party: id or code. |
| `owner.party.subtype` | Value: id or code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Kind of a new community: id or code. |
| `owner.party.name` | string |  | Name; for a community composed from the members when left out. |
| `owner.party.contact_id` | Value: id or code |  | For type individual or company: the existing contact. |
| `owner.party.lang` | string |  | Correspondence language, e.g. de_CH. |
| `owner.party.members` | List of object |  | Members of a new community. |
| `owner.party.allow_duplicate` | boolean |  | Create even if a community with the same members exists. |
| `unit` | Value: id or code | yes | Unit owned: its id; a unit of a property whose mandate is of type condominium. |
| `share` | number |  | Share as a fraction above 0 up to 1, default 1; on every day the shares of a unit add up to at most 1, e.g. a parking space to 1/12. |
| `date_start` | date |  | Owner from; default today. |
| `owner_occupied` | boolean |  | The owner lives in the unit; false when it is let to others. |
| `note` | string |  | Note. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
