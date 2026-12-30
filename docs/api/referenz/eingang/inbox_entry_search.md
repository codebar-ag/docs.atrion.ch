---
description: "atrion API inbox_entry_search (GET /inbox_entries): Sucht Einträge des Eingangs nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_search

`GET /api/atrion/v1/inbox_entries`

Sucht Einträge des Eingangs nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `inbox_entry_search` |
| Recht | atrion_inbox.group_inbox |
| Art | lesend |
| Operation | `inbox_entry.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen, im ursprünglichen Dateinamen, im Betreff, im Absender und im Text der Datei. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[name]`, `filter[state]`, `filter[status]`, `filter[source]`, `filter[sender_email]`, `filter[document_type]`, `filter[mandate]`, `filter[property]`, `filter[party]`, `filter[date]`, `filter[filing]`, `filter[corrected]`, `filter[received_at][<]`, `filter[received_at][<=]`, `filter[received_at][>]`, `filter[received_at][>=]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
