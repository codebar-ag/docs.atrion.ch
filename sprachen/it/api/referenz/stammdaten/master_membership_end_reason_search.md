---
description: "atrion API master_membership_end_reason_search (GET /master_membership_end_reasons): Searches master membership end reasons by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_membership_end_reason_search

`GET /api/atrion/v1/master_membership_end_reasons`

Searches master membership end reasons by filter, free text and sort. Returns one page and a cursor for the next.

| Proprietà | Valore |
|---|---|
| Strumento MCP | solo REST |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `master_membership_end_reason.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the membership end reason. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filtri:** `filter[code]`, `filter[name]`, `filter[active]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
