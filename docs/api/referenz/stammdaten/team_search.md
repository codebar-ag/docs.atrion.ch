---
description: "atrion API team_search (GET /teams): Searches teams by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_search

`GET /api/atrion/v1/teams`

Searches teams by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `team_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `team.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the team. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`, `filter[responsible_user]`, `filter[clerk_user]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
