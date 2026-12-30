---
description: "atrion API lease_tenancy_search (GET /lease_tenancies): Cerca i conduttori dei contratti per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_tenancy_search

`GET /api/atrion/v1/lease_tenancies`

Cerca i conduttori dei contratti per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_tenancy_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `lease_tenancy.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del conduttore di un contratto. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `at` | query |  | Giorno di riferimento: solo i conduttori di quel giorno, per es. chi locava l'appartamento il 30 giugno. |

**Filtri:** `filter[lease]`, `filter[party]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
