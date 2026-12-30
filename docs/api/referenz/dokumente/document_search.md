---
description: "atrion API document_search (GET /documents): Sucht Dokumente nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_search

`GET /api/atrion/v1/documents`

Sucht Dokumente nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `document.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen, im Text der Datei, in der Referenz, der Art, dem Absender und den Datensätzen. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `record` | Abfrage |  | Nur die Dokumente dieses Datensatzes und was darunter liegt, z. B. einer Liegenschaft mit ihren Objekten. |

**Filter:** `filter[reference]`, `filter[name]`, `filter[type]`, `filter[origin]`, `filter[signed]`, `filter[date]`, `filter[valid_until][is_null]`, `filter[valid_until][<]`, `filter[valid_until][<=]`, `filter[valid_until][>]`, `filter[valid_until][>=]`, `filter[sender]`, `filter[retain_until][is_null]`, `filter[retain_until][<]`, `filter[retain_until][>=]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
