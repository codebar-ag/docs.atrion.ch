---
description: "atrion API mandate_create (POST /mandates): Creates a mandate."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_create

`POST /api/atrion/v1/mandates`

Creates a mandate. With dry_run it only checks and returns all errors.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `mandate_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `mandate.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `legal_owner` | object |  | Who owns the property: exactly one of contact (a person or company) and party (e.g. a community of owners). Changing it later is recorded in the history. |
| `legal_owner.contact` | object |  | An existing contact (id) or the data of a new one. |
| `legal_owner.contact.id` | integer |  | Id of an existing contact; leave out to create one. |
| `legal_owner.contact.name` | string |  | Name of a company, or the full name of a person. |
| `legal_owner.contact.first_name` | string |  | First name of a person. |
| `legal_owner.contact.last_name` | string |  | Last name of a person. |
| `legal_owner.contact.is_company` | boolean |  | True for a company. |
| `legal_owner.contact.gender` | Valore: id o codice (`female`, `male`, `other`) |  | Gender of a person: id or code. |
| `legal_owner.contact.lang` | string |  | Correspondence language, e.g. de_CH. |
| `legal_owner.contact.street` | string |  | Street. |
| `legal_owner.contact.house_number` | string |  | House number. |
| `legal_owner.contact.zip` | string |  | Postcode. |
| `legal_owner.contact.city` | string |  | Place. |
| `legal_owner.contact.allow_duplicate` | boolean |  | Create even if a contact with the same name exists. |
| `legal_owner.party` | object |  | An existing party (id) or the data of a new one. |
| `legal_owner.party.id` | integer |  | Id of an existing party; leave out to create one. |
| `legal_owner.party.type` | Valore: id o codice (`individual`, `company`, `community`) |  | Kind of a new party: id or code. |
| `legal_owner.party.subtype` | Valore: id o codice (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `other`) |  | Kind of a new community: id or code. |
| `legal_owner.party.name` | string |  | Name; for a community composed from the members when left out. |
| `legal_owner.party.contact_id` | integer |  | For type individual or company: the existing contact. |
| `legal_owner.party.lang` | string |  | Correspondence language, e.g. de_CH. |
| `legal_owner.party.members` | Elenco di object |  | Members of a new community. |
| `legal_owner.party.allow_duplicate` | boolean |  | Create even if a community with the same members exists. |
| `number` | string |  | Mandate number, e.g. 1001; proposed from the sequence when left out. Changes only in draft. |
| `type` | Valore: id o codice (`rental`, `condominium`, `cooperative`) | sì | Kind of property management: id or code of atrion.master.mandate.type; changes only in draft. |
| `date_start` | date |  | Start of management; default today. |
| `date_end` | date |  | End of management. Given at creation, the mandate starts as terminated: it stays active until then, and a past date makes it archivable right away. Needs termination_reason; only atrion Administrator and the import. Later only through mandate.terminate. |
| `termination_reason` | Valore: id o codice (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) |  | Why the mandate ends: id or code of atrion.master.termination.reason; at creation only together with date_end. |
| `management_unit` | Valore: id o codice |  | Management unit: id or code of atrion.management.unit. Required when more than one is active; default: the only active one. |
| `management_scope` | Valore: id o codice (`full`, `administrative`, `technical`) |  | Kind of management: id or code of atrion.master.management.scope; default full. |
| `vat_option` | boolean |  | Opted for VAT |
| `vat_number` | string |  | VAT number of the mandate company. |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_date` | date-time |  | Imported on |
| `team` | Valore: id o codice |  | The team that looks after this mandate. |
