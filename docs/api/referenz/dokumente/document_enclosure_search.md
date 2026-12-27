---
description: "atrion API document_enclosure_search (GET /document_enclosures): Sucht Beilagen nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_search

`GET /api/atrion/v1/document_enclosures`

Sucht Beilagen nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_enclosure_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `document_enclosure.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Beilage. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[name]`, `filter[edition]`, `filter[language]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
