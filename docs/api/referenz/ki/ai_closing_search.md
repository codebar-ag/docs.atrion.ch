---
description: "atrion API ai_closing_search (GET /ai_closings): Sucht Monatsbelege der KI-Nutzung nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_closing_search

`GET /api/atrion/v1/ai_closings`

Sucht Monatsbelege der KI-Nutzung nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_closing_search` |
| Recht | atrion Administrator |
| Art | lesend |
| Operation | `ai_closing.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des Monatsbelegs der KI-Nutzung. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[month]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
