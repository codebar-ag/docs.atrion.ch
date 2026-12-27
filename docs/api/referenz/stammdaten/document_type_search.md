---
description: "atrion API document_type_search (GET /document_types): Sucht Dokumentarten nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_type_search

`GET /api/atrion/v1/document_types`

Sucht Dokumentarten nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_type_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `document_type.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Dokumentart. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[code]`, `filter[name]`, `filter[allow_mandate]`, `filter[allow_property]`, `filter[allow_building]`, `filter[allow_unit]`, `filter[allow_lease]`, `filter[allow_party]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
