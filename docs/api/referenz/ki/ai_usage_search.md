---
description: "atrion API ai_usage_search (GET /ai_usages): Sucht Einträge des Token-Verbrauchs nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_search

`GET /api/atrion/v1/ai_usages`

Sucht Einträge des Token-Verbrauchs nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_usage_search` |
| Recht | atrion Administrator |
| Art | lesend |
| Operation | `ai_usage.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des Eintrags des Token-Verbrauchs. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[called_at][>=]`, `filter[called_at][<]`, `filter[use]`, `filter[kind]`, `filter[provider]`, `filter[model]`, `filter[day][>=]`, `filter[day][<]`, `filter[cost_state]`, `filter[user]`, `filter[client]`, `filter[source]`, `filter[status]`, `filter[record_model]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
