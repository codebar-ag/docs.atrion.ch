---
description: "atrion API privacy_request_search (GET /privacy_requests): Sucht Datenschutzbegehren nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_search

`GET /api/atrion/v1/privacy_requests`

Sucht Datenschutzbegehren nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `privacy_request_search` |
| Recht | atrion_privacy.group_person_export |
| Art | lesend |
| Operation | `privacy_request.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht in der Nummer und im Namen der Person. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[number]`, `filter[kind]`, `filter[contact]`, `filter[date_received]`, `filter[date_due]`, `filter[responsible]`, `filter[state]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
