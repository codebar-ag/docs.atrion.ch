---
description: "atrion API-Referenz: Kontakte und Adressen. Jede Operation mit Pfad, MCP-Werkzeug, Recht und Eingabefeldern."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/technik/api/openapi.json, bitte nicht von Hand ändern. -->

# Kontakte und Adressen

Personen und Firmen mit ihren weiteren Adressen.

### contact_search

`GET /api/atrion/v1/contacts`

Searches contacts by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `contact.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the contact. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[number]`, `filter[name]`, `filter[is_company]`, `filter[company]`, `filter[search_key]`, `filter[first_name]`, `filter[last_name]`, `filter[industry]`, `filter[gender]`, `filter[date_of_birth]`, `filter[date_of_death]`, `filter[nationality]`, `filter[legal_form]`, `filter[business_uid]`, `filter[vat_number]`, `filter[lang]`, `filter[notification_channel]`, `filter[tags]`, `filter[email]`, `filter[active]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[canton]`, `filter[country]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### contact_create

`POST /api/atrion/v1/contacts`

Creates a contact. With dry_run it only checks and returns all errors.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `contact.create` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | Abfrage |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `communications` | Liste von object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `bank_accounts` | Liste von object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `allow_duplicate` | boolean |  | Create even if a possible duplicate exists (otherwise 409 possible-duplicate with the candidates). |
| `name` | string |  | Full name; for people composed from first and last name when left out. |
| `is_company` | boolean |  | True for a company, false for a person. |
| `company` | Wert: Id oder Code |  | Company this person is a contact person of. |
| `search_key` | string |  | Short name to find the contact quickly. |
| `first_name` | string |  | First name |
| `last_name` | string |  | Last name |
| `name_addition` | string |  | Extra line in the address block. |
| `nickname` | string |  | Nickname |
| `academic_title` | string |  | For example Dr. or Prof. |
| `industry` | Wert: Id oder Code |  | Industry or occupation: id or code of atrion.master.industry (Stammdaten). |
| `gender` | Wert: Id oder Code (`female`, `male`, `other`) |  | Gender |
| `date_of_birth` | date |  | Date of birth |
| `date_of_death` | date |  | Date of death |
| `nationality` | Wert: Id oder Code |  | Nationality: id or ISO 3166 code of the country, e.g. CH. |
| `place_of_origin` | string |  | Place of origin |
| `canton_of_origin` | Wert: Id oder Code |  | Canton of origin |
| `marital_status` | Wert: Id oder Code (`single`, `married`, `registered_partnership`, `divorced`, `widowed`) |  | Marital status |
| `occupation` | string |  | Job Position |
| `employer` | string |  | Employer |
| `residence_permit` | Wert: Id oder Code (`l`, `b`, `c`, `ci`, `g`) |  | Residence permit |
| `residence_permit_until` | date |  | Residence permit until |
| `legal_form` | Wert: Id oder Code (`ag`, `gmbh`, `cooperative`, `association`, `foundation`, `sole_proprietorship`, `partnership`, `public_body`, `other`) |  | Legal form |
| `business_uid` | string |  | Swiss business identification number, CHE-123.456.789. |
| `vat_number` | string |  | You can use '/' to indicate that the customer has no Tax ID. |
| `commercial_register` | string |  | Commercial register number |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |
| `notification_channel` | Wert: Id oder Code (`post`, `email`, `portal`) |  | How letters and notices reach the contact. |
| `tags` | Liste von Wert: Id oder Code |  | Tags |
| `note` | string |  | Notes |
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
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Import source |
| `import_internal_key` | string |  | Internal import key |
| `import_reference` | string |  | Import reference |
| `import_date` | date-time |  | Imported on |


### contact_read

`GET /api/atrion/v1/contacts/{id}`

Reads one contact by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_read` |
| Recht | atrion User |
| Art | lesend |
| Operation | `contact.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### contact_update

`PATCH /api/atrion/v1/contacts/{id}`

Changes fields of a contact. Fields left out stay as they are.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `contact.update` Version 1 |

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
| `communications` | Liste von object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `bank_accounts` | Liste von object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `name` | string |  | Full name; for people composed from first and last name when left out. |
| `company` | Wert: Id oder Code |  | Company this person is a contact person of. |
| `search_key` | string |  | Short name to find the contact quickly. |
| `first_name` | string |  | First name |
| `last_name` | string |  | Last name |
| `name_addition` | string |  | Extra line in the address block. |
| `nickname` | string |  | Nickname |
| `academic_title` | string |  | For example Dr. or Prof. |
| `industry` | Wert: Id oder Code |  | Industry or occupation: id or code of atrion.master.industry (Stammdaten). |
| `gender` | Wert: Id oder Code (`female`, `male`, `other`) |  | Gender |
| `date_of_birth` | date |  | Date of birth |
| `date_of_death` | date |  | Date of death |
| `nationality` | Wert: Id oder Code |  | Nationality: id or ISO 3166 code of the country, e.g. CH. |
| `place_of_origin` | string |  | Place of origin |
| `canton_of_origin` | Wert: Id oder Code |  | Canton of origin |
| `marital_status` | Wert: Id oder Code (`single`, `married`, `registered_partnership`, `divorced`, `widowed`) |  | Marital status |
| `occupation` | string |  | Job Position |
| `employer` | string |  | Employer |
| `residence_permit` | Wert: Id oder Code (`l`, `b`, `c`, `ci`, `g`) |  | Residence permit |
| `residence_permit_until` | date |  | Residence permit until |
| `legal_form` | Wert: Id oder Code (`ag`, `gmbh`, `cooperative`, `association`, `foundation`, `sole_proprietorship`, `partnership`, `public_body`, `other`) |  | Legal form |
| `business_uid` | string |  | Swiss business identification number, CHE-123.456.789. |
| `vat_number` | string |  | You can use '/' to indicate that the customer has no Tax ID. |
| `commercial_register` | string |  | Commercial register number |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |
| `notification_channel` | Wert: Id oder Code (`post`, `email`, `portal`) |  | How letters and notices reach the contact. |
| `tags` | Liste von Wert: Id oder Code |  | Tags |
| `note` | string |  | Notes |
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


### contact_archive

`POST /api/atrion/v1/contacts/{id}/archive`

Archives a contact. It stays stored and can be restored; nothing is deleted.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `contact.archive` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |


### contact_move

`POST /api/atrion/v1/contacts/{id}/move`

Moves a contact to a new main address from a date on. The old main address stays as an ended address, so the history is kept.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_move` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `contact.move` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date |  | Day of the move; default today. The old main address ends the day before. |
| `street` | string | ja | Street. |
| `house_number` | string |  | House number. |
| `house_number_suffix` | string |  | Suffix, for example a. |
| `street2` | string |  | Second address line. |
| `zip` | string | ja | Postcode. |
| `city` | string | ja | Place. |
| `canton` | integer |  | Id of the canton (res.country.state). |
| `country` | Wert: Id oder Code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `care_of` | string |  | c/o. |
| `po_box` | string |  | PO box. |


### address_search

`GET /api/atrion/v1/addresses`

Searches addresses by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `address_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `address.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the address. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[contact]`, `filter[type]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[canton]`, `filter[country]`, `filter[date_start]`, `filter[date_end]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### address_create

`POST /api/atrion/v1/addresses`

Creates a address. With dry_run it only checks and returns all errors.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `address_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `address.create` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | Abfrage |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `contact` | Wert: Id oder Code | ja | Contact or address contact of the party the address belongs to. |
| `type` | Wert: Id oder Code (`invoice`, `delivery`, `other`, `correspondence`, `payout`) | ja | Kept in Odoo's own field type, which Odoo uses for invoice and delivery addresses. |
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
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Import source |
| `import_internal_key` | string |  | Internal import key |
| `import_reference` | string |  | Import reference |
| `import_date` | date-time |  | Imported on |


### address_read

`GET /api/atrion/v1/addresses/{id}`

Reads one address by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `address_read` |
| Recht | atrion User |
| Art | lesend |
| Operation | `address.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### address_update

`PATCH /api/atrion/v1/addresses/{id}`

Changes fields of a address. Fields left out stay as they are.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `address_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `address.update` Version 1 |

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


### address_archive

`POST /api/atrion/v1/addresses/{id}/archive`

Archives a address. It stays stored and can be restored; nothing is deleted.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `address_archive` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `address.archive` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
