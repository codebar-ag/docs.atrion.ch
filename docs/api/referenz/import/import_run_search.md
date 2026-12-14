---
description: "atrion API import_run_search (GET /import_runs): Sucht Importläufe nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_search

`GET /api/atrion/v1/import_runs`

Sucht Importläufe nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `import_run_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `import_run.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des Importlaufs. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[source]`, `filter[kind]`, `filter[state]`, `filter[date_start]`, `filter[date_end]`, `filter[user]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
