---
description: "atrion API master_lease_termination_reason_search (GET /master_lease_termination_reasons): Cerca i motivi di disdetta dei contratti per filtro, testo libero …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_lease_termination_reason_search

`GET /api/atrion/v1/master_lease_termination_reasons`

Cerca i motivi di disdetta dei contratti per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | solo REST |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `master_lease_termination_reason.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del motivo di disdetta di un contratto. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[code]`, `filter[name]`, `filter[active]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
