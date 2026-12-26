---
description: "atrion API ai_provider_search (GET /ai_providers): Sucht KI-Provider nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_search

`GET /api/atrion/v1/ai_providers`

Sucht KI-Provider nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_provider_search` |
| Recht | atrion Administrator |
| Art | lesend |
| Operation | `ai_provider.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des KI-Providers. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[name]`, `filter[kind]`, `filter[personal_data_allowed]`, `filter[status]`, `filter[key_set]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
