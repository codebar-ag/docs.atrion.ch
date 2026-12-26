---
description: "atrion API price_index_search (GET /price_indexes): Sucht Werte des Landesindex der Konsumentenpreise nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_search

`GET /api/atrion/v1/price_indexes`

Sucht Werte des Landesindex der Konsumentenpreise nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `price_index_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `price_index.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des Landesindex der Konsumentenpreise. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[month]`, `filter[base_month]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
