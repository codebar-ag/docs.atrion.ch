---
description: "atrion API-Referenz: Mandate. Jede Operation mit Pfad, MCP-Werkzeug, Recht und Eingabefeldern."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/technik/api/openapi.json, bitte nicht von Hand ändern. -->

# Mandate

Mandate anlegen, suchen, ändern und durch ihren Lebenslauf führen.

### mandate_search

`GET /api/atrion/v1/mandates`

Searches mandates by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `mandate.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the mandate. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[number]`, `filter[name]`, `filter[type]`, `filter[state]`, `filter[active]`, `filter[date_start]`, `filter[date_end]`, `filter[termination_date]`, `filter[termination_reason]`, `filter[management_unit]`, `filter[region]`, `filter[management_scope]`, `filter[vat_option]`, `filter[zip]`, `filter[city]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### mandate_create

`POST /api/atrion/v1/mandates`

Creates a mandate. With dry_run it only checks and returns all errors.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `mandate.create` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | Abfrage |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `legal_owner` | object |  | Who owns the property: exactly one of contact (a person or company) and party (e.g. a community of owners). Changing it later is recorded in the history. |
| `legal_owner.contact` | object |  | An existing contact (id) or the data of a new one. |
| `legal_owner.contact.id` | integer |  | Id of an existing contact; leave out to create one. |
| `legal_owner.contact.name` | string |  | Name of a company, or the full name of a person. |
| `legal_owner.contact.first_name` | string |  | First name of a person. |
| `legal_owner.contact.last_name` | string |  | Last name of a person. |
| `legal_owner.contact.is_company` | boolean |  | True for a company. |
| `legal_owner.contact.gender` | Wert: Id oder Code (`female`, `male`, `other`) |  | Gender of a person: id or code. |
| `legal_owner.contact.lang` | string |  | Correspondence language, e.g. de_CH. |
| `legal_owner.contact.street` | string |  | Street. |
| `legal_owner.contact.house_number` | string |  | House number. |
| `legal_owner.contact.zip` | string |  | Postcode. |
| `legal_owner.contact.city` | string |  | Place. |
| `legal_owner.contact.allow_duplicate` | boolean |  | Create even if a contact with the same name exists. |
| `legal_owner.party` | object |  | An existing party (id) or the data of a new one. |
| `legal_owner.party.id` | integer |  | Id of an existing party; leave out to create one. |
| `legal_owner.party.type` | Wert: Id oder Code (`individual`, `company`, `community`) |  | Kind of a new party: id or code. |
| `legal_owner.party.subtype` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `other`) |  | Kind of a new community: id or code. |
| `legal_owner.party.name` | string |  | Name; for a community composed from the members when left out. |
| `legal_owner.party.contact_id` | integer |  | For type individual or company: the existing contact. |
| `legal_owner.party.lang` | string |  | Correspondence language, e.g. de_CH. |
| `legal_owner.party.members` | Liste von object |  | Members of a new community. |
| `legal_owner.party.allow_duplicate` | boolean |  | Create even if a community with the same members exists. |
| `number` | string |  | Mandate number, e.g. 1001; proposed from the sequence when left out. Changes only in draft. |
| `type` | Wert: Id oder Code (`rental`, `condominium`, `cooperative`) | ja | Kind of property management: id or code of atrion.master.mandate.type; changes only in draft. |
| `date_start` | date |  | Start of management; default today. |
| `date_end` | date |  | End of management. Given at creation, the mandate starts as terminated: it stays active until then, and a past date makes it archivable right away. Needs termination_reason; only atrion Administrator and the import. Later only through mandate.terminate. |
| `termination_reason` | Wert: Id oder Code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) |  | Why the mandate ends: id or code of atrion.master.termination.reason; at creation only together with date_end. |
| `management_unit` | Wert: Id oder Code |  | Management unit: id or code of atrion.master.management.unit. Required when more than one is active; default: the only active one. |
| `region` | Wert: Id oder Code |  | Region |
| `management_scope` | Wert: Id oder Code (`full`, `administrative`, `technical`) |  | Kind of management: id or code of atrion.master.management.scope; default full. |
| `vat_option` | boolean |  | Opted for VAT |
| `vat_number` | string |  | VAT number of the mandate company. |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_date` | date-time |  | Imported on |


### mandate_read

`GET /api/atrion/v1/mandates/{id}`

Reads one mandate by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_read` |
| Recht | atrion User |
| Art | lesend |
| Operation | `mandate.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### mandate_update

`PATCH /api/atrion/v1/mandates/{id}`

Changes fields of a mandate. Fields left out stay as they are.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `mandate.update` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | Abfrage |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `legal_owner` | object |  | Who owns the property: exactly one of contact (a person or company) and party (e.g. a community of owners). Changing it later is recorded in the history. |
| `legal_owner.contact` | object |  | An existing contact (id) or the data of a new one. |
| `legal_owner.contact.id` | integer |  | Id of an existing contact; leave out to create one. |
| `legal_owner.contact.name` | string |  | Name of a company, or the full name of a person. |
| `legal_owner.contact.first_name` | string |  | First name of a person. |
| `legal_owner.contact.last_name` | string |  | Last name of a person. |
| `legal_owner.contact.is_company` | boolean |  | True for a company. |
| `legal_owner.contact.gender` | Wert: Id oder Code (`female`, `male`, `other`) |  | Gender of a person: id or code. |
| `legal_owner.contact.lang` | string |  | Correspondence language, e.g. de_CH. |
| `legal_owner.contact.street` | string |  | Street. |
| `legal_owner.contact.house_number` | string |  | House number. |
| `legal_owner.contact.zip` | string |  | Postcode. |
| `legal_owner.contact.city` | string |  | Place. |
| `legal_owner.contact.allow_duplicate` | boolean |  | Create even if a contact with the same name exists. |
| `legal_owner.party` | object |  | An existing party (id) or the data of a new one. |
| `legal_owner.party.id` | integer |  | Id of an existing party; leave out to create one. |
| `legal_owner.party.type` | Wert: Id oder Code (`individual`, `company`, `community`) |  | Kind of a new party: id or code. |
| `legal_owner.party.subtype` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `other`) |  | Kind of a new community: id or code. |
| `legal_owner.party.name` | string |  | Name; for a community composed from the members when left out. |
| `legal_owner.party.contact_id` | integer |  | For type individual or company: the existing contact. |
| `legal_owner.party.lang` | string |  | Correspondence language, e.g. de_CH. |
| `legal_owner.party.members` | Liste von object |  | Members of a new community. |
| `legal_owner.party.allow_duplicate` | boolean |  | Create even if a community with the same members exists. |
| `number` | string |  | Mandate number, e.g. 1001; proposed from the sequence when left out. Changes only in draft. |
| `type` | Wert: Id oder Code (`rental`, `condominium`, `cooperative`) |  | Kind of property management: id or code of atrion.master.mandate.type; changes only in draft. |
| `date_start` | date |  | Start of management; default today. |
| `management_unit` | Wert: Id oder Code |  | Management unit: id or code of atrion.master.management.unit. Required when more than one is active; default: the only active one. |
| `region` | Wert: Id oder Code |  | Region |
| `management_scope` | Wert: Id oder Code (`full`, `administrative`, `technical`) |  | Kind of management: id or code of atrion.master.management.scope; default full. |
| `vat_option` | boolean |  | Opted for VAT |
| `vat_number` | string |  | VAT number of the mandate company. |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |


### mandate_activate

`POST /api/atrion/v1/mandates/{id}/activate`

Activates a mandate in draft after checking its basic data (name, address, start). Returns all missing data at once. Only atrion Administrator and the import.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_activate` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `mandate.activate` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |


### mandate_archive

`POST /api/atrion/v1/mandates/{id}/archive`

Archives a mandate. It stays stored and can be restored; nothing is deleted.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `mandate.archive` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |


### mandate_reactivate

`POST /api/atrion/v1/mandates/{id}/reactivate`

Takes back a termination, or brings an archived mandate back to active. Only atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_reactivate` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `mandate.reactivate` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |


### mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Terminates an active mandate: it stays active until date_end. Only atrion Administrator and the import.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_terminate` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `mandate.terminate` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `termination_date` | date | ja | Day the termination was given. |
| `date_end` | date | ja | Last day of the management. |
| `termination_reason` | Wert: Id oder Code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | ja | Why the mandate ends: id or code; unknown for imported legacy data. |
