---
description: "atrion API master_membership_end_reason_search (GET /master_membership_end_reasons): Searches master membership end reasons by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_membership_end_reason_search

`GET /api/atrion/v1/master_membership_end_reasons`

Searches master membership end reasons by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_membership_end_reason.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the membership end reason. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[code]`, `filter[name]`, `filter[active]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
