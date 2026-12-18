---
description: "atrion API party_update (PATCH /parties/{id}): Changes fields of a party."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_update

`PATCH /api/atrion/v1/parties/{id}`

Changes fields of a party. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `party_update` |
| Right | atrion User |
| Type | writing |
| Operation | `party.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `bank_accounts` | List of object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `canton` | Value: id or code |  | State |
| `care_of` | string |  | c/o |
| `city` | string |  | City |
| `communications` | List of object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `country` | Value: id or code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `decedent` | Value: id or code |  | For a community of heirs: the deceased person (contact); the community is named after them. |
| `house_number` | string |  | House |
| `house_number_suffix` | string |  | For example a in 12a. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |
| `notification_channel` | Value: id or code (`post`, `email`, `portal`) |  | How letters and notices reach the contact. |
| `po_box` | string |  | Number of the PO box. |
| `street` | string |  | Street Name |
| `street2` | string |  | Street2 |
| `subtype` | Value: id or code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Kind of community: id or code of atrion.master.community.type; only for type community. |
| `zip` | string |  | Zip |
