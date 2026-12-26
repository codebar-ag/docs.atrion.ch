---
description: "atrion API reference_rate_search (GET /reference_rates): Sucht Referenzzinssätze nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# reference_rate_search

`GET /api/atrion/v1/reference_rates`

Sucht Referenzzinssätze nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `reference_rate_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `reference_rate.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des Referenzzinssatzes. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[rate]`, `filter[valid_from]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
