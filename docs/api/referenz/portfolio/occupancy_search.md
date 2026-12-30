---
description: "atrion API occupancy_search (GET /occupancies): Sucht Belegungen nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_search

`GET /api/atrion/v1/occupancies`

Sucht Belegungen nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `occupancy_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `occupancy.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Belegung. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `at` | Abfrage |  | Stichtag: nur Belegungen an diesem Tag, z. B. die Leerstände am 31. Dezember. |

**Filter:** `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[kind]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[vacancy_reason]`, `filter[counts_vacant]`, `filter[origin]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`, `filter[lease]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
