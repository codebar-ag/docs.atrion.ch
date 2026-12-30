---
description: "atrion API contact_search (GET /contacts): Sucht Kontakte nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_search

`GET /api/atrion/v1/contacts`

Sucht Kontakte nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `contact.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des Kontakts. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[number]`, `filter[name]`, `filter[is_company]`, `filter[company]`, `filter[search_key]`, `filter[first_name][ilike]`, `filter[last_name]`, `filter[industry]`, `filter[gender]`, `filter[date_of_birth]`, `filter[date_of_death][is_null]`, `filter[nationality]`, `filter[legal_form]`, `filter[business_uid]`, `filter[vat_number]`, `filter[lang]`, `filter[notification_channel]`, `filter[tags][in]`, `filter[email]`, `filter[phone]`, `filter[active]`, `filter[street][ilike]`, `filter[zip]`, `filter[city]`, `filter[canton]`, `filter[municipality]`, `filter[country]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`, `filter[anonymised_on][is_null]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
