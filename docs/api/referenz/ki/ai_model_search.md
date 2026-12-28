---
description: "atrion API ai_model_search (GET /ai_models): Sucht KI-Modelle nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_model_search

`GET /api/atrion/v1/ai_models`

Sucht KI-Modelle nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_model_search` |
| Recht | atrion Administrator |
| Art | lesend |
| Operation | `ai_model.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des KI-Modells. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[provider]`, `filter[name]`, `filter[listed]`, `filter[withdrawn]`, `filter[category]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
