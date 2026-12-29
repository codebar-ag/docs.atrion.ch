---
description: "atrion API setting_search (GET /settings): Sucht Einstellungen nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# setting_search

`GET /api/atrion/v1/settings`

Sucht Einstellungen nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `setting_search` |
| Recht | atrion Administrator |
| Art | lesend |
| Operation | `setting.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Einstellung. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[key]`, `filter[name]`, `filter[type]`, `filter[per_mandate]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
