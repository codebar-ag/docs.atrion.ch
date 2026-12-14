---
description: "atrion API-Referenz: Parteien und Mitgliedschaften. Jede Operation mit Pfad, MCP-Werkzeug, Recht und Eingabefeldern."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/technik/api/openapi.json, bitte nicht von Hand ändern. -->

# Parteien und Mitgliedschaften

Parteien (Person, Firma, Gemeinschaft) und ihre Mitglieder mit Rolle und Anteil.

### party_find_duplicates

`POST /api/atrion/v1/op/party.find_duplicates`

Finds possible duplicates before creating: contacts by normalised name with postcode, date of birth or UID, and communities with the same members.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_find_duplicates` |
| Recht | atrion User |
| Art | lesend |
| Operation | `party.find_duplicates` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `name` | string |  | Name of a person or company. |
| `zip` | string |  | Postcode, narrows the name match. |
| `date_of_birth` | date |  | Date of birth, narrows the name match. |
| `business_uid` | string |  | UID, narrows the name match. |
| `member_ids` | Liste von integer |  | Contact ids: finds communities with exactly these current members. |


### party_search

`GET /api/atrion/v1/parties`

Searches parties by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `party.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the party. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[number]`, `filter[name]`, `filter[type]`, `filter[subtype]`, `filter[notification_channel]`, `filter[email]`, `filter[active]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[canton]`, `filter[country]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### party_create

`POST /api/atrion/v1/parties`

Creates a party. With dry_run it only checks and returns all errors.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `party.create` Version 1 |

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
| `members` | Liste von object |  | Members of a new community. |
| `contact_id` | integer |  | For type individual or company: the existing contact. Without it a new contact is created from name. |
| `date_start` | date |  | For individual or company: member from; default today. |
| `name` | string |  | Name; for a community composed from the members when left out. |
| `type` | Wert: Id oder Code (`individual`, `company`, `community`) | ja | Kind of party: id or code of atrion.master.party.type. |
| `subtype` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `other`) |  | Kind of community: id or code of atrion.master.community.type; only for type community. |
| `notification_channel` | Wert: Id oder Code (`post`, `email`, `portal`) |  | How letters and notices reach the contact. |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |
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
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_date` | date-time |  | Party imported on |


### party_read

`GET /api/atrion/v1/parties/{id}`

Reads one party by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_read` |
| Recht | atrion User |
| Art | lesend |
| Operation | `party.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### party_update

`PATCH /api/atrion/v1/parties/{id}`

Changes fields of a party. Fields left out stay as they are.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `party.update` Version 1 |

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
| `name` | string |  | Name; for a community composed from the members when left out. |
| `subtype` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `other`) |  | Kind of community: id or code of atrion.master.community.type; only for type community. |
| `notification_channel` | Wert: Id oder Code (`post`, `email`, `portal`) |  | How letters and notices reach the contact. |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |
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


### party_archive

`POST /api/atrion/v1/parties/{id}/archive`

Archives a party. It stays stored and can be restored; nothing is deleted.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `party.archive` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |


### party_move

`POST /api/atrion/v1/parties/{id}/move`

Moves a party to a new address from a date on. The old address stays as an ended address, so the history is kept.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_move` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `party.move` Version 1 |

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


### membership_search

`GET /api/atrion/v1/memberships`

Searches memberships by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `membership_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `membership.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the membership. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |
| `at` | Abfrage |  | Key date: only memberships active on that day, e.g. who was a member on 1 March 2027. |

**Filter:** `filter[party]`, `filter[contact]`, `filter[role]`, `filter[date_start]`, `filter[date_end]`, `filter[end_reason]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### membership_create

`POST /api/atrion/v1/memberships`

Creates a membership. With dry_run it only checks and returns all errors.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `membership_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `membership.create` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | Abfrage |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `party` | Wert: Id oder Code | ja | Party |
| `contact` | Wert: Id oder Code | ja | Member |
| `role` | Wert: Id oder Code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `member`) |  | Role: id or code of atrion.master.membership.role; default member. |
| `share` | number |  | Fraction between 0 and 1, for example a co-ownership quota. |
| `date_start` | date |  | Member from |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_date` | date-time |  | Imported on |


### membership_read

`GET /api/atrion/v1/memberships/{id}`

Reads one membership by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `membership_read` |
| Recht | atrion User |
| Art | lesend |
| Operation | `membership.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### membership_correct

`POST /api/atrion/v1/memberships/{id}/correct`

Corrects dates, share or role of a membership afterwards, with a required note. Only atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `membership_correct` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `membership.correct` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_start` | date |  | Corrected start. |
| `date_end` | date oder null |  | Corrected end; null makes it current again. |
| `share` | number oder null |  | Corrected share. |
| `role` | Wert: Id oder Code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `member`) |  | Corrected role: id or code of atrion.master.membership.role. |
| `end_reason` | Wert: Id oder Code (`sale`, `death`, `divorce`, `left`, `other`) oder null |  | Corrected end reason. |
| `correction_note` | string | ja | Why the data is corrected. |


### membership_end

`POST /api/atrion/v1/memberships/{id}/end`

Ends a membership on a date with a reason. The membership stays in the history.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `membership_end` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `membership.end` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_end` | date | ja | Last day of the membership. |
| `end_reason` | Wert: Id oder Code (`sale`, `death`, `divorce`, `left`, `other`) | ja | Why it ends: id or code of atrion.master.membership.end.reason. |
