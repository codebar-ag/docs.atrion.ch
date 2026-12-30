---
description: "atrion API lease_form_duty_search (GET /lease_form_duties): Sucht Gebiete mit Formularpflicht für den Anfangsmietzins nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_form_duty_search

`GET /api/atrion/v1/lease_form_duties`

Sucht Gebiete mit Formularpflicht für den Anfangsmietzins nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_form_duty_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `lease_form_duty.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des Gebiets mit Formularpflicht für den Anfangsmietzins. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[code]`, `filter[name]`, `filter[canton]`, `filter[active]`, `filter[district_bfs]`, `filter[municipality_bfs]`, `filter[date_start][is_null]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[yearly]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
