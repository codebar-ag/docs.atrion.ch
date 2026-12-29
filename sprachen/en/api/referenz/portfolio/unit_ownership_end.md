---
description: "atrion API unit_ownership_end (POST /unit_ownerships/{id}/end): Changes the owner of a condominium unit: ends the ownership on a day with a reason, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_end

`POST /api/atrion/v1/unit_ownerships/{id}/end`

Changes the owner of a condominium unit: ends the ownership on a day with a reason, optionally with the successor from the next day. It stays in the history; the members of the community of condominium owners follow.

| Property | Value |
|---|---|
| MCP tool | `unit_ownership_end` |
| Right | atrion User |
| Type | writing |
| Operation | `unit_ownership.end` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_end` | date | yes | Last day of the ownership. |
| `end_reason` | Value: id or code (`sale`, `death`, `divorce`, `left`, `other`) | yes | Why it ends: id or code, e.g. sale or death. |
| `successor` | object |  | Buyer or heirs, owners from the day after date_end, in the same step. |
| `successor.owner` | object | yes | Who owns from the next day, given as for unit_ownership.create. |
| `successor.owner.contact` | object |  | An existing contact (id) or the data of a new one. |
| `successor.owner.contact.allow_duplicate` | boolean |  | Create even if a contact with the same name exists. |
| `successor.owner.contact.city` | string |  | Place. |
| `successor.owner.contact.first_name` | string |  | First name of a person. |
| `successor.owner.contact.gender` | Value: id or code (`male`, `female`, `other`) |  | Gender of a person: id or code. |
| `successor.owner.contact.house_number` | string |  | House number. |
| `successor.owner.contact.id` | uuid |  | Id of an existing contact; leave out to create one. |
| `successor.owner.contact.is_company` | boolean |  | True for a company. |
| `successor.owner.contact.lang` | string |  | Correspondence language, e.g. de_CH. |
| `successor.owner.contact.last_name` | string |  | Last name of a person. |
| `successor.owner.contact.name` | string |  | Name of a company, or the full name of a person. |
| `successor.owner.contact.street` | string |  | Street. |
| `successor.owner.contact.zip` | string |  | Postcode. 4 digits in Switzerland and Liechtenstein, elsewhere at most 10 letters and digits besides spaces and hyphens. |
| `successor.owner.party` | object |  | An existing party (id) or the data of a new one. |
| `successor.owner.party.allow_duplicate` | boolean |  | Create even if a community with the same members exists. |
| `successor.owner.party.community_type` | Value: id or code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Kind of a new community: id or code. |
| `successor.owner.party.contact` | Value: id or code |  | For type individual or company: the existing contact. |
| `successor.owner.party.date_start` | date or null |  | For type individual or company: the day from which it is its own member; null, also the default: nobody knows, it holds for every day. |
| `successor.owner.party.id` | uuid |  | Id of an existing party; leave out to create one. |
| `successor.owner.party.lang` | string |  | Correspondence language, e.g. de_CH. |
| `successor.owner.party.members` | List of object |  | Members of a new community. |
| `successor.owner.party.name` | string |  | Name; for a community composed from the members when left out. |
| `successor.owner.party.type` | Value: id or code (`individual`, `company`, `community`) |  | Kind of a new party: id or code. |
| `successor.owner_occupied` | boolean |  | The new owner lives in the unit. |
| `successor.share` | object or null |  | Share as a fraction; default the ended share. |
