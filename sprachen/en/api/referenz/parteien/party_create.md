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
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `allow_duplicate` | boolean |  | Create even if a possible duplicate exists (otherwise 409 possible-duplicate with the candidates). |
| `bank_accounts` | List of object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `canton` | Value: id or code |  | State |
| `care_of` | string |  | c/o |
| `city` | string |  | City |
| `communications` | List of object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `community_type` | Value: id or code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Kind of community: id or code of atrion.master.community.type; only for type community. |
| `contact` | uuid |  | For type individual or company: the existing contact. Without it a new contact is created from name. |
| `country` | Value: id or code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `date_start` | date or null |  | For individual or company: the day from which it is its own member; null, also the default: nobody knows, it holds for every day. |
| `decedent` | Value: id or code |  | For a community of heirs: the deceased person (contact); the community is named after them. |
| `email` | string |  | Main email address of the address contact, stored in lower case; further ones in communications. |
| `house_number` | string |  | House |
| `house_number_suffix` | string |  | For example a in 12a. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |
| `members` | List of object |  | Members of a new community. |
| `name` | string |  | Name. A community of any kind may be given one: it stays when members or addresses change. Left out or null, the name is formed from its kind and current members, for condominium owners from the address of their property. A person or company carries the name of its contact: give it only to create one without contact, and change it at the contact. |
| `note` | string |  | Note on the party. It is kept with the address contact: a community has its own, a person or company shares it with its contact (note of the contact). |
| `notification_channel` | Value: id or code (`post`, `email`, `portal`) |  | How letters and notices reach the contact. |
| `phone` | string |  | Main phone number of the address contact, stored as E.164; further ones in communications. |
| `po_box` | string |  | Number of the PO box. |
| `po_box_only` | boolean |  | True for a PO box without a number: the letter says only «PO box». With a number in po_box that one counts. |
| `street` | string |  | Street Name |
| `street2` | string |  | Street2 |
| `type` | Value: id or code (`individual`, `company`, `community`) | yes | Kind of party: id or code of atrion.master.party.type. It changes only while the party has no members and no mandate. |
| `website` | string |  | Main website of the address contact; further ones in communications. |
| `zip` | string |  | Postcode. 4 digits in Switzerland and Liechtenstein, elsewhere at most 10 letters and digits besides spaces and hyphens. |
