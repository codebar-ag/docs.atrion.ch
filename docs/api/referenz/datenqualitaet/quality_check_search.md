---
description: "atrion API quality_check_search (GET /quality_checks): Sucht Datenprüfungen nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_check_search

`GET /api/atrion/v1/quality_checks`

Sucht Datenprüfungen nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `quality_check_search` |
| Recht | atrion Administrator |
| Art | lesend |
| Operation | `quality_check.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Datenprüfung. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[code]`, `filter[category]`, `filter[source]`, `filter[enabled]`, `filter[interval]`, `filter[last_run_at][is_null]`, `filter[last_run_at][<]`, `filter[last_run_at][>=]`, `filter[last_error][is_null]`, `filter[run_requested]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
