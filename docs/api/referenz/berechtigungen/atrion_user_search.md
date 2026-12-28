---
description: "atrion API atrion_user_search (GET /atrion_users): Sucht atrion Benutzer nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# atrion_user_search

`GET /api/atrion/v1/atrion_users`

Sucht atrion Benutzer nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `atrion_user_search` |
| Recht | atrion Administrator |
| Art | lesend |
| Operation | `atrion_user.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des Benutzers. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[name]`, `filter[login]`, `filter[active]`, `filter[teams]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
