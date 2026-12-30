---
description: "atrion API membership_search (GET /memberships): Cerca le appartenenze per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_search

`GET /api/atrion/v1/memberships`

Cerca le appartenenze per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `membership_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `membership.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome dell'appartenenza. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `at` | query |  | Data di riferimento: solo le appartenenze attive quel giorno, p. es. chi era membro il 1° marzo 2027. |

**Filtri:** `filter[party]`, `filter[contact]`, `filter[role]`, `filter[date_start][is_null]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[end_reason]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
