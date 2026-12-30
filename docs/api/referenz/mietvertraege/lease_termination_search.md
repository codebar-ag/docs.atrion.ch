---
description: "atrion API lease_termination_search (GET /lease_terminations): Sucht Kündigungen von Mietverträgen nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_termination_search

`GET /api/atrion/v1/lease_terminations`

Sucht Kündigungen von Mietverträgen nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_termination_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `lease_termination.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Kündigung eines Mietvertrags. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[lease]`, `filter[terminated_by]`, `filter[kind]`, `filter[reason]`, `filter[date_received][is_null]`, `filter[date_received][<=]`, `filter[date_received][>=]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[date_returned][is_null]`, `filter[date_returned][<=]`, `filter[date_returned][>=]`, `filter[date_withdrawn][is_null]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
