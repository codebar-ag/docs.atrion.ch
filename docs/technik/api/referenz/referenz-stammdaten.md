---
description: "atrion API-Referenz: Stammdaten. Jede Operation mit Pfad, MCP-Werkzeug, Recht und Eingabefeldern."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/technik/api/openapi.json, bitte nicht von Hand ändern. -->

# Stammdaten

Die Auswahllisten. Gesperrte Listen gibt es nur über REST zum Lesen.

### master_address_type_search

`GET /api/atrion/v1/master_address_types`

Searches master address types by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_address_type.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the address type. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_address_type_read

`GET /api/atrion/v1/master_address_types/{id}`

Reads one address type by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_address_type.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_bank_usage_search

`GET /api/atrion/v1/master_bank_usages`

Searches master bank usages by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_bank_usage.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the bank account usage. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_bank_usage_read

`GET /api/atrion/v1/master_bank_usages/{id}`

Reads one bank account usage by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_bank_usage.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_communication_type_search

`GET /api/atrion/v1/master_communication_types`

Searches master communication types by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_communication_type.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the communication type. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_communication_type_read

`GET /api/atrion/v1/master_communication_types/{id}`

Reads one communication type by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_communication_type.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_community_type_search

`GET /api/atrion/v1/master_community_types`

Searches master community types by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_community_type.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the kind of community. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_community_type_read

`GET /api/atrion/v1/master_community_types/{id}`

Reads one kind of community by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_community_type.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_data_lists

`POST /api/atrion/v1/op/master_data.lists`

Returns every master data list of atrion at once: per list its values with id, code, labels in German, French, Italian and English, position and active flag. The importer checks its code mappings against it.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_data.lists` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |


### master_gender_search

`GET /api/atrion/v1/master_genders`

Searches master genders by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_gender.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the gender. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_gender_read

`GET /api/atrion/v1/master_genders/{id}`

Reads one gender by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_gender.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_industry_search

`GET /api/atrion/v1/master_industries`

Searches master industries by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_industry_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_industry.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the industry or occupation. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_industry_create

`POST /api/atrion/v1/master_industries`

Creates a industry or occupation. With dry_run it only checks and returns all errors.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_industry_create` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_industry.create` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | Abfrage |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `code` | string | ja | Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `name` | string | ja | Name |
| `sequence` | integer |  | Sequence |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_date` | date-time |  | Imported on |


### master_industry_read

`GET /api/atrion/v1/master_industries/{id}`

Reads one industry or occupation by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_industry_read` |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_industry.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_industry_update

`PATCH /api/atrion/v1/master_industries/{id}`

Changes fields of a industry or occupation. Fields left out stay as they are.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_industry_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_industry.update` Version 1 |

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
| `code` | string |  | Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `name` | string |  | Name |
| `sequence` | integer |  | Sequence |


### master_industry_archive

`POST /api/atrion/v1/master_industries/{id}/archive`

Archives a industry or occupation. It stays stored and can be restored; nothing is deleted.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_industry_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_industry.archive` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |


### master_legal_form_search

`GET /api/atrion/v1/master_legal_forms`

Searches master legal forms by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_legal_form.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the legal form. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_legal_form_read

`GET /api/atrion/v1/master_legal_forms/{id}`

Reads one legal form by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_legal_form.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_management_scope_search

`GET /api/atrion/v1/master_management_scopes`

Searches master management scopes by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_management_scope.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the kind of management. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_management_scope_read

`GET /api/atrion/v1/master_management_scopes/{id}`

Reads one kind of management by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_management_scope.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_management_unit_search

`GET /api/atrion/v1/master_management_units`

Searches master management units by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_management_unit_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_management_unit.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the management unit. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_management_unit_create

`POST /api/atrion/v1/master_management_units`

Creates a management unit. With dry_run it only checks and returns all errors.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_management_unit_create` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_management_unit.create` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | Abfrage |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `code` | string | ja | Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `name` | string | ja | Name |
| `sequence` | integer |  | Sequence |
| `address_contact` | Wert: Id oder Code |  | Address and sender of letters from this unit. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_date` | date-time |  | Imported on |


### master_management_unit_read

`GET /api/atrion/v1/master_management_units/{id}`

Reads one management unit by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_management_unit_read` |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_management_unit.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_management_unit_update

`PATCH /api/atrion/v1/master_management_units/{id}`

Changes fields of a management unit. Fields left out stay as they are.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_management_unit_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_management_unit.update` Version 1 |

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
| `code` | string |  | Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `name` | string |  | Name |
| `sequence` | integer |  | Sequence |
| `address_contact` | Wert: Id oder Code |  | Address and sender of letters from this unit. |


### master_management_unit_archive

`POST /api/atrion/v1/master_management_units/{id}/archive`

Archives a management unit. It stays stored and can be restored; nothing is deleted.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_management_unit_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_management_unit.archive` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |


### master_mandate_state_search

`GET /api/atrion/v1/master_mandate_states`

Searches master mandate states by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_mandate_state.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the mandate status. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_mandate_state_read

`GET /api/atrion/v1/master_mandate_states/{id}`

Reads one mandate status by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_mandate_state.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_mandate_type_search

`GET /api/atrion/v1/master_mandate_types`

Searches master mandate types by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_mandate_type.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the mandate type. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_mandate_type_read

`GET /api/atrion/v1/master_mandate_types/{id}`

Reads one mandate type by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_mandate_type.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_marital_status_search

`GET /api/atrion/v1/master_marital_statuses`

Searches master marital statuses by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_marital_status.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the marital status. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_marital_status_read

`GET /api/atrion/v1/master_marital_statuses/{id}`

Reads one marital status by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_marital_status.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_membership_end_reason_search

`GET /api/atrion/v1/master_membership_end_reasons`

Searches master membership end reasons by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_membership_end_reason.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the membership end reason. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_membership_end_reason_read

`GET /api/atrion/v1/master_membership_end_reasons/{id}`

Reads one membership end reason by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_membership_end_reason.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_membership_role_search

`GET /api/atrion/v1/master_membership_roles`

Searches master membership roles by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_membership_role.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the membership role. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_membership_role_read

`GET /api/atrion/v1/master_membership_roles/{id}`

Reads one membership role by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_membership_role.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_notification_channel_search

`GET /api/atrion/v1/master_notification_channels`

Searches master notification channels by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_notification_channel.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the notification channel. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_notification_channel_read

`GET /api/atrion/v1/master_notification_channels/{id}`

Reads one notification channel by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_notification_channel.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_party_type_search

`GET /api/atrion/v1/master_party_types`

Searches master party types by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_party_type.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the party type. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_party_type_read

`GET /api/atrion/v1/master_party_types/{id}`

Reads one party type by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_party_type.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_region_search

`GET /api/atrion/v1/master_regions`

Searches master regions by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_region_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_region.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the region. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_region_create

`POST /api/atrion/v1/master_regions`

Creates a region. With dry_run it only checks and returns all errors.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_region_create` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_region.create` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | Abfrage |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `code` | string | ja | Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `name` | string | ja | Name |
| `sequence` | integer |  | Sequence |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_date` | date-time |  | Imported on |


### master_region_read

`GET /api/atrion/v1/master_regions/{id}`

Reads one region by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_region_read` |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_region.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_region_update

`PATCH /api/atrion/v1/master_regions/{id}`

Changes fields of a region. Fields left out stay as they are.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_region_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_region.update` Version 1 |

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
| `code` | string |  | Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `name` | string |  | Name |
| `sequence` | integer |  | Sequence |


### master_region_archive

`POST /api/atrion/v1/master_regions/{id}/archive`

Archives a region. It stays stored and can be restored; nothing is deleted.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_region_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_region.archive` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |


### master_residence_permit_search

`GET /api/atrion/v1/master_residence_permits`

Searches master residence permits by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_residence_permit.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the residence permit. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_residence_permit_read

`GET /api/atrion/v1/master_residence_permits/{id}`

Reads one residence permit by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_residence_permit.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### master_termination_reason_search

`GET /api/atrion/v1/master_termination_reasons`

Searches master termination reasons by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_termination_reason.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the termination reason. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### master_termination_reason_read

`GET /api/atrion/v1/master_termination_reasons/{id}`

Reads one termination reason by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_termination_reason.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
