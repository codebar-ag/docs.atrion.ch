---
description: "atrion API lease_tenancy_search (GET /lease_tenancies): Sucht Mietparteien der Verträge nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_tenancy_search

`GET /api/atrion/v1/lease_tenancies`

Sucht Mietparteien der Verträge nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_tenancy_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `lease_tenancy.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Mietpartei eines Mietvertrags. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `at` | Abfrage |  | Stichtag: nur die Mietparteien dieses Tages, z. B. wer die Wohnung am 30. Juni mietete. |

**Filter:** `filter[lease]`, `filter[party]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
