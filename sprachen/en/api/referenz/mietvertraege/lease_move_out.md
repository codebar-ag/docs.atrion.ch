---
description: "atrion API lease_move_out (POST /leases/{id}/move_out): Records the move-out of a terminated lease: the day the unit was returned and the new address, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_move_out

`POST /api/atrion/v1/leases/{id}/move_out`

Records the move-out of a terminated lease: the day the unit was returned and the new address, stored as correspondence address with its first day at the contacts of the tenant. Given again, it replaces the address recorded before.

| Property | Value |
|---|---|
| MCP tool | `lease_move_out` |
| Right | atrion User |
| Type | writing |
| Operation | `lease.move_out` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `address_from` | date |  | First day of the new address; default the day of the return, else the end of the lease. |
| `contacts` | List of uuid |  | Contacts of the tenant the new address belongs to; default all. |
| `date_returned` | date |  | Day the unit was returned, today or before. |
| `new_address` | object |  | Where the tenant lives after the move-out. |
| `new_address.canton` | Value: id or code |  | Canton: its id or its code, e.g. ZH. |
| `new_address.care_of` | string |  | c/o. |
| `new_address.city` | string | yes | Place. |
| `new_address.country` | Value: id or code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `new_address.house_number` | string |  | House number. |
| `new_address.house_number_suffix` | string |  | Suffix, for example a. |
| `new_address.po_box` | string |  | Number of the PO box. |
| `new_address.po_box_only` | boolean |  | True for a PO box without a number: the letter says only «PO box». With a number in po_box that one counts. |
| `new_address.street` | string |  | Street; it may only be missing with a PO box. |
| `new_address.street2` | string |  | Second address line. |
| `new_address.zip` | string | yes | Postcode. 4 digits in Switzerland and Liechtenstein, elsewhere at most 10 letters and digits besides spaces and hyphens. |
