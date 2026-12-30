---
description: "atrion API lease_search (GET /leases): Sucht Mietverträge nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_search

`GET /api/atrion/v1/leases`

Sucht Mietverträge nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `lease.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht in der Nummer, der bisherigen Mieternummer und den Mietparteien. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `at` | Abfrage |  | Stichtag: nur die Mietverträge, die an diesem Tag laufen, z. B. am 31. Dezember; Entwürfe laufen nie. |

**Filter:** `filter[number]`, `filter[previous_tenant_number]`, `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[main_lease]`, `filter[type]`, `filter[party]`, `filter[date_start]`, `filter[date_fixed_end][is_null]`, `filter[date_fixed_end][<=]`, `filter[date_fixed_end][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[handed_over]`, `filter[index_clause]`, `filter[option_kind]`, `filter[option_date][is_null]`, `filter[option_date][<=]`, `filter[option_date][>=]`, `filter[option_until][is_null]`, `filter[option_until][<=]`, `filter[option_until][>=]`, `filter[family_home]`, `filter[state]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`, `filter[joint_liability]`, `filter[several_liable]`, `filter[vat_option]`, `filter[vat_option_start]`, `filter[vat_option_end]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
