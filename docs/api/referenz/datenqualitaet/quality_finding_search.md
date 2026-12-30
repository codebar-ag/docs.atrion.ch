---
description: "atrion API quality_finding_search (GET /quality_findings): Sucht Befunde nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_search

`GET /api/atrion/v1/quality_findings`

Sucht Befunde nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `quality_finding_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `quality_finding.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des Befunds einer Datenprüfung. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `record` | Abfrage |  | Nur Befunde dieses Datensatzes: die Id eines Kontakts, Mandats, einer Liegenschaft, eines Gebäudes, Objekts oder Mietvertrags. |

**Filter:** `filter[check]`, `filter[category]`, `filter[problem]`, `filter[state]`, `filter[next_step]`, `filter[mandate]`, `filter[first_found_at][<]`, `filter[first_found_at][>=]`, `filter[last_found_at][<]`, `filter[last_found_at][>=]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
