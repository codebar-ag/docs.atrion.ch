---
description: "atrion API address_create (POST /addresses): Creates a address."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_create

`POST /api/atrion/v1/addresses`

Creates a address. With dry_run it only checks and returns all errors.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `address_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `address.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `contact` | Valore: id o codice | sì | Contact or address contact of the party the address belongs to. |
| `type` | Valore: id o codice (`invoice`, `delivery`, `other`, `correspondence`, `payout`) | sì | Kept in Odoo's own field type, which Odoo uses for invoice and delivery addresses. |
| `name` | string |  | Recipient name if different. |
| `street` | string |  | Street Name |
| `house_number` | string |  | House |
| `house_number_suffix` | string |  | For example a in 12a. |
| `street2` | string |  | Street2 |
| `zip` | string |  | Zip |
| `city` | string |  | City |
| `canton` | Valore: id o codice |  | State |
| `country` | Valore: id o codice |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `care_of` | string |  | c/o |
| `po_box` | string |  | PO box |
| `address_block_manual` | boolean |  | Keep the address block as typed; it is no longer generated. |
| `date_start` | date |  | Valid from |
| `date_end` | date |  | Valid until |
| `reported_date` | date |  | When the change of address was reported. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Import source |
| `import_internal_key` | string |  | Internal import key |
| `import_reference` | string |  | Import reference |
| `import_date` | date-time |  | Imported on |
