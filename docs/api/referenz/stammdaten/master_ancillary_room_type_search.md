---
description: "atrion API master_ancillary_room_type_search (GET /master_ancillary_room_types): Sucht Arten von Nebenräumen nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_ancillary_room_type_search

`GET /api/atrion/v1/master_ancillary_room_types`

Sucht Arten von Nebenräumen nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_ancillary_room_type.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Art von Nebenraum. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
