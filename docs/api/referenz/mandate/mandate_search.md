---
description: "atrion API mandate_search (GET /mandates): Sucht Mandate nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_search

`GET /api/atrion/v1/mandates`

Sucht Mandate nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `mandate.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des Mandats. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[number]`, `filter[name]`, `filter[type]`, `filter[state]`, `filter[active]`, `filter[date_start]`, `filter[date_end]`, `filter[termination_date][<=]`, `filter[termination_date][>=]`, `filter[termination_date][is_null]`, `filter[termination_reason]`, `filter[management_unit]`, `filter[teams]`, `filter[management_scope]`, `filter[vat_option]`, `filter[vat_liable]`, `filter[vat_liable_start][<=]`, `filter[vat_liable_start][>=]`, `filter[vat_liable_start][is_null]`, `filter[vat_period]`, `filter[zip]`, `filter[city]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
