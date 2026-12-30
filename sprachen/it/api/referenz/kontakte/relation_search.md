---
description: "atrion API relation_search (GET /relations): Cerca le relazioni per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_search

`GET /api/atrion/v1/relations`

Cerca le relazioni per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `relation_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `relation.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome della relazione. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `at` | query |  | Data di riferimento: solo le relazioni in corso quel giorno. |
| `contact` | query |  | Solo le relazioni di questo contatto, in entrambe le direzioni (rappresentato o rappresentante). |

**Filtri:** `filter[contact]`, `filter[related_contact]`, `filter[relation_type]`, `filter[category]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[end_reason]`, `filter[correspondence_to]`, `filter[scope]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
