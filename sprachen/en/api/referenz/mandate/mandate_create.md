---
description: "atrion API mandate_create (POST /mandates): Creates a mandate."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_create

`POST /api/atrion/v1/mandates`

Creates a mandate. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `mandate_create` |
| Right | atrion User |
| Type | writing |
| Operation | `mandate.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_end` | date |  | End of management. Given at creation, the mandate starts as terminated: it stays active until then, and a past date makes it archivable right away. Needs termination_reason; only atrion Administrator. Later only through mandate.terminate. |
| `date_start` | date |  | Start of management; default today. Once the mandate is active it changes only with a reason. |
| `fiscal_year_end_month` | string: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12` |  | Month whose last day closes the financial year: 1 to 12, as text; default 12. Once the mandate is active it changes only with a reason. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |
| `legal_owner` | object |  | Who owns the property, always a party: exactly one of party (a person, company or community) and contact, which stands for its own person or company party (found or created). Changing it later is recorded in the history. |
| `legal_owner.contact` | object |  | An existing contact (id) or the data of a new one. |
| `legal_owner.contact.allow_duplicate` | boolean |  | Create even if a contact with the same name exists. |
| `legal_owner.contact.city` | string |  | Place. |
| `legal_owner.contact.first_name` | string |  | First name of a person. |
| `legal_owner.contact.gender` | Value: id or code (`male`, `female`, `other`) |  | Gender of a person: id or code. |
| `legal_owner.contact.house_number` | string |  | House number. |
| `legal_owner.contact.id` | uuid |  | Id of an existing contact; leave out to create one. |
| `legal_owner.contact.is_company` | boolean |  | True for a company. |
| `legal_owner.contact.lang` | string |  | Correspondence language, e.g. de_CH. |
| `legal_owner.contact.last_name` | string |  | Last name of a person. |
| `legal_owner.contact.name` | string |  | Name of a company, or the full name of a person. |
| `legal_owner.contact.street` | string |  | Street. |
| `legal_owner.contact.zip` | string |  | Postcode. 4 digits in Switzerland and Liechtenstein, elsewhere at most 10 letters and digits besides spaces and hyphens. |
| `legal_owner.party` | object |  | An existing party (id) or the data of a new one. |
| `legal_owner.party.allow_duplicate` | boolean |  | Create even if a community with the same members exists. |
| `legal_owner.party.community_type` | Value: id or code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Kind of a new community: id or code. |
| `legal_owner.party.contact` | Value: id or code |  | For type individual or company: the existing contact. |
| `legal_owner.party.date_start` | date or null |  | For type individual or company: the day from which it is its own member; null, also the default: nobody knows, it holds for every day. |
| `legal_owner.party.id` | uuid |  | Id of an existing party; leave out to create one. |
| `legal_owner.party.lang` | string |  | Correspondence language, e.g. de_CH. |
| `legal_owner.party.members` | List of object |  | Members of a new community. |
| `legal_owner.party.name` | string |  | Name; for a community composed from the members when left out. |
| `legal_owner.party.type` | Value: id or code (`individual`, `company`, `community`) |  | Kind of a new party: id or code. |
| `management_scope` | Value: id or code (`full`, `administrative`, `technical`) |  | Kind of management: id or code of atrion.master.management.scope; default full. |
| `management_unit` | Value: id or code |  | Management unit: id or code of atrion.management.unit. Required when more than one is active; default: the only active one. |
| `number` | string |  | Mandate number, e.g. 1001; proposed from the sequence when left out. Changes only in draft. |
| `retention_years` | integer |  | Years its documents are kept at least after its end; 10 or more, default 10. |
| `teams` | List of Value: id or code |  | Teams that look after the mandate, beside those of its management unit; their members see it. The whole list of ids; one at a time: team.attach and team.detach. |
| `termination_reason` | Value: id or code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) |  | Why the mandate ends: id or code of atrion.master.termination.reason; at creation only together with date_end. |
| `type` | Value: id or code (`rental`, `condominium`, `cooperative`) | yes | Kind of property management: id or code of atrion.master.mandate.type; changes only in draft. |
| `vat_liable` | boolean |  | The bookkeeping of the mandate is registered for VAT (with vat_number). |
| `vat_liable_start` | date |  | Liable for VAT from this day; needs vat_liable. |
| `vat_number` | string |  | VAT number of the mandate company. |
| `vat_option` | boolean |  | Default for new properties: opted for VAT from the start of their management. |
| `vat_period` | string: `month`, `quarter`, `half_year`, `year` |  | How often the VAT return is due: month, quarter (default), half_year or year. |
