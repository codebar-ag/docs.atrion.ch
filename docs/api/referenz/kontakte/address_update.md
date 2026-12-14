---
description: "atrion API address_update (PATCH /addresses/{id}): Changes fields of a address."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_update

`PATCH /api/atrion/v1/addresses/{id}`

Changes fields of a address. Fields left out stay as they are.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `address_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `address.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | Abfrage |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `type` | Wert: Id oder Code (`invoice`, `delivery`, `other`, `correspondence`, `payout`) |  | Kept in Odoo's own field type, which Odoo uses for invoice and delivery addresses. |
| `name` | string |  | Recipient name if different. |
| `street` | string |  | Street Name |
| `house_number` | string |  | House |
| `house_number_suffix` | string |  | For example a in 12a. |
| `street2` | string |  | Street2 |
| `zip` | string |  | Zip |
| `city` | string |  | City |
| `canton` | Wert: Id oder Code |  | State |
| `country` | Wert: Id oder Code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `care_of` | string |  | c/o |
| `po_box` | string |  | PO box |
| `address_block_manual` | boolean |  | Keep the address block as typed; it is no longer generated. |
| `date_start` | date |  | Valid from |
| `date_end` | date |  | Valid until |
| `reported_date` | date |  | When the change of address was reported. |
