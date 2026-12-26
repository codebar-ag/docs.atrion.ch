---
description: "atrion API document_template_search (GET /document_templates): Sucht Dokumentvorlagen nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_search

`GET /api/atrion/v1/document_templates`

Sucht Dokumentvorlagen nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_template_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `document_template.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Dokumentvorlage. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `released` | Abfrage |  | True: nur Vorlagen, aus denen Dokumente entstehen können. |

**Filter:** `filter[name]`, `filter[document_type]`, `filter[layout]`, `filter[model]`, `filter[state]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
