---
description: "atrion API-Referenz: Import. Jede Operation mit Pfad, MCP-Werkzeug, Recht und Eingabefeldern."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/technik/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

Importläufe für die Übernahme aus einem Vorsystem und Sammelaufrufe.

### import_run_search

`GET /api/atrion/v1/import_runs`

Searches import runs by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `import_run_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `import_run.search` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the import run. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[source]`, `filter[kind]`, `filter[state]`, `filter[date_start]`, `filter[date_end]`, `filter[user]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.


### import_run_read

`GET /api/atrion/v1/import_runs/{id}`

Reads one import run by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `import_run_read` |
| Recht | atrion User |
| Art | lesend |
| Operation | `import_run.read` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |


### import_run_finish

`POST /api/atrion/v1/import_runs/{id}/finish`

Finishes a running import run and stores its report: counts per kind of data, no personal data. Only the user who started the run or atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `import_run_finish` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `import_run.finish` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `report` | Objekt | ja | Counts only, per kind of data: {"contact": {"source": 1916, "created": 1900, "skipped": 16}}. Names in snake_case, numbers at least 0; never values of records. |


### import_run_revert

`POST /api/atrion/v1/import_runs/{id}/revert`

Deletes the records one import run created (memberships, mandates with their company, parties, settings, communications, bank accounts, addresses, contacts), in reverse load order. Records the run only changed stay. Only before go-live; only atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `import_run_revert` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `import_run.revert` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |


### import_run_start

`POST /api/atrion/v1/op/import_run.start`

Starts a run of the atrion importer and returns its id. Send it with every batch of the run: the audit notes it on every write and import_run.revert finds the records it created. Only an API client with the import right or atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `import_run_start` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `import_run.start` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `source` | string: `rimo_r5`, `immotop2`, `other` | ja | Legacy system the data comes from. |
| `kind` | string: `dry_run`, `import` | ja | dry_run when the batches are sent with dry_run, import when they are saved. |


### batch

`POST /api/atrion/v1/batch`

The entries run in order, each in its own savepoint: a failed entry does not stop the others. One result per entry. A rate limit counts the batch once.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | je nach Operation |
| Art | – |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | Abfrage |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `entries` | Liste von object | ja |  |
| `import_run` | integer |  | Id of a running import run: every entry belongs to it. Same as header atrion-Import-Run. |


### data_go_live

`POST /api/atrion/v1/op/data.go_live`

Ends the takeover of the legacy data: once and irreversibly. Afterwards data.reset and import_run.revert refuse. Only atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `data_go_live` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `data.go_live` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `database` | string | ja | Name of the database, as a confirmation that the right atrion is meant. |


### data_reset

`POST /api/atrion/v1/op/data.reset`

Deletes all business data of atrion before go-live: memberships, mandates with their company, parties, contacts with addresses, communications and bank accounts, and the management units, regions and industries the import brought. Numbering starts again. Users, settings, API clients, Odoo contacts and the audit stay. Only atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `data_reset` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `data.reset` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

**Eingabe**

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `database` | string | ja | Name of the database, as a confirmation that the right atrion is meant. |


### data_status

`POST /api/atrion/v1/op/data.status`

Tells whether atrion is live (data.go_live done), and since when; before it data can be reset.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `data_status` |
| Recht | atrion User |
| Art | lesend |
| Operation | `data.status` Version 1 |

**Parameter**

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
