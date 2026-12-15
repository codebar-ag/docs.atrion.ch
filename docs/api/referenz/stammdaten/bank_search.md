---
description: "atrion API bank_search (GET /banks): Sucht Banken des Bankenstamms nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# bank_search

`GET /api/atrion/v1/banks`

Sucht Banken des Bankenstamms nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `bank_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `bank.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Bank im Bankenstamm. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[iid]`, `filter[name]`, `filter[bic]`, `filter[type]`, `filter[qr_iid]`, `filter[zip]`, `filter[city]`, `filter[country]`, `filter[merged]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
