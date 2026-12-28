---
description: "atrion API privacy_request_search (GET /privacy_requests): Cerca le richieste di protezione dei dati per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_search

`GET /api/atrion/v1/privacy_requests`

Cerca le richieste di protezione dei dati per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `privacy_request_search` |
| Diritto | atrion_privacy.group_person_export |
| Tipo | lettura |
| Operazione | `privacy_request.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel numero e nel nome della persona. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[number]`, `filter[kind]`, `filter[contact]`, `filter[date_received]`, `filter[date_due]`, `filter[responsible]`, `filter[state]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
