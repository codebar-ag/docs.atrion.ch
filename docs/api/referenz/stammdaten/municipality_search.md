---
description: "atrion API municipality_search (GET /municipalities): Sucht Gemeinden nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# municipality_search

`GET /api/atrion/v1/municipalities`

Sucht Gemeinden nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `municipality_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `municipality.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Gemeinde. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[bfs_number]`, `filter[name]`, `filter[district]`, `filter[canton]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
