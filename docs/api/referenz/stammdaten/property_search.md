---
description: "atrion API property_search (GET /properties): Sucht Liegenschaften nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_search

`GET /api/atrion/v1/properties`

Sucht Liegenschaften nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `property_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `property.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Liegenschaft. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[mandate]`, `filter[number]`, `filter[name]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[municipality]`, `filter[canton]`, `filter[type]`, `filter[ownership_form]`, `filter[egrid]`, `filter[state]`, `filter[active]`, `filter[analytic_account]`, `filter[date_start]`, `filter[date_end]`, `filter[vat_option]`, `filter[vat_option_start]`, `filter[vat_option_end]`, `filter[vat_option_art22]`, `filter[vat_option_full]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
