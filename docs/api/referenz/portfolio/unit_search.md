---
description: "atrion API unit_search (GET /units): Sucht Objekte nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_search

`GET /api/atrion/v1/units`

Sucht Objekte nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `unit_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `unit.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des Objekts. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `at` | Abfrage |  | Stichtag: nur Objekte, die an diesem Tag bestehen, z. B. die Objekte am 31. Dezember. |

**Filter:** `filter[property]`, `filter[mandate]`, `filter[building]`, `filter[number]`, `filter[full_number]`, `filter[name]`, `filter[type]`, `filter[usage]`, `filter[floor]`, `filter[rooms]`, `filter[area_m2][<]`, `filter[area_m2][<=]`, `filter[area_m2][>]`, `filter[area_m2][>=]`, `filter[fit_out_standard]`, `filter[equipment]`, `filter[ewid]`, `filter[oto_id]`, `filter[vacancy_reason]`, `filter[occupancy_state]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
