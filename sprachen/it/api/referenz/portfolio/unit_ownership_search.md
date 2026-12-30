---
description: "atrion API unit_ownership_search (GET /unit_ownerships): Cerca i proprietari degli oggetti per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_search

`GET /api/atrion/v1/unit_ownerships`

Cerca i proprietari degli oggetti per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `unit_ownership_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `unit_ownership.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del proprietario di un oggetto. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `at` | query |  | Data di riferimento: solo la proprietà in quel giorno, p. es. a chi apparteneva l'oggetto il 31 dicembre. |

**Filtri:** `filter[unit]`, `filter[property]`, `filter[party]`, `filter[share_percent]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[owner_occupied]`, `filter[end_reason]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
