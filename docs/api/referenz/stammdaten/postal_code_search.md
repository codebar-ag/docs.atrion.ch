---
description: "atrion API postal_code_search (GET /postal_codes): Sucht Postleitzahlen nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# postal_code_search

`GET /api/atrion/v1/postal_codes`

Sucht Postleitzahlen nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `postal_code_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `postal_code.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Postleitzahl. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[zip]`, `filter[additional_number]`, `filter[name]`, `filter[source]`, `filter[zip_type]`, `filter[canton]`, `filter[country]`, `filter[municipality]`, `filter[language]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
