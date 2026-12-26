---
description: "atrion API party_create (POST /parties): Creates a party."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_create

`POST /api/atrion/v1/parties`

Creates a party. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `party_create` |
| Right | atrion User |
| Type | writing |
| Operation | `party.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `communications` | List of object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `bank_accounts` | List of object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `allow_duplicate` | boolean |  | Create even if a possible duplicate exists (otherwise 409 possible-duplicate with the candidates). |
| `members` | List of object |  | Members of a new community. |
| `contact_id` | uuid |  | For type individual or company: the existing contact. Without it a new contact is created from name. |
| `date_start` | date |  | For individual or company: member from; default today. |
| `name` | string |  | Name. Only for a new person or company without contact_id (the name of the new contact). A person or company carries the name of its contact; a community's name is formed from its current members and kind and cannot be given. |
| `type` | Value: id or code (`individual`, `company`, `community`) | yes | Kind of party: id or code of atrion.master.party.type. |
| `subtype` | Value: id or code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Kind of community: id or code of atrion.master.community.type; only for type community. |
| `decedent` | Value: id or code |  | For a community of heirs: the deceased person (contact); the community is named after them. |
| `notification_channel` | Value: id or code (`post`, `email`, `portal`) |  | How letters and notices reach the contact. |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |
| `email` | string |  | Main email address of the address contact, stored in lower case; further ones in communications. |
| `phone` | string |  | Main phone number of the address contact, stored as E.164; further ones in communications. |
| `website` | string |  | Main website of the address contact; further ones in communications. |
| `street` | string |  | Street Name |
| `house_number` | string |  | House |
| `house_number_suffix` | string |  | For example a in 12a. |
| `street2` | string |  | Street2 |
| `zip` | string |  | Zip |
| `city` | string |  | City |
| `canton` | Value: id or code |  | State |
| `country` | Value: id or code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `care_of` | string |  | c/o |
| `po_box` | string |  | Number of the PO box. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
