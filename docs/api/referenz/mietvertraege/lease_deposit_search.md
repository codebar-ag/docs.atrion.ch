---
description: "atrion API lease_deposit_search (GET /lease_deposits): Sucht Kautionen nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_search

`GET /api/atrion/v1/lease_deposits`

Sucht Kautionen nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_deposit_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `lease_deposit.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Kaution. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[lease]`, `filter[property]`, `filter[mandate]`, `filter[type]`, `filter[amount_agreed]`, `filter[date_paid][is_null]`, `filter[date_paid][<=]`, `filter[date_paid][>=]`, `filter[institution]`, `filter[date_released][is_null]`, `filter[date_released][<=]`, `filter[date_released][>=]`, `filter[state]`, `filter[outstanding]`, `filter[to_release]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
