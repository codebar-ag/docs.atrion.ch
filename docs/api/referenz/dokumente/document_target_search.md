---
description: "atrion API document_target_search (GET /document_targets): Sucht benötigte Dokumente nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_target_search

`GET /api/atrion/v1/document_targets`

Sucht benötigte Dokumente nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_target_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `document_target.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des benötigten Dokuments. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[kind]`, `filter[type]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
