---
description: "atrion API lease_form_search (GET /lease_forms): Cerca i moduli cantonali per la pigione iniziale per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_form_search

`GET /api/atrion/v1/lease_forms`

Cerca i moduli cantonali per la pigione iniziale per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_form_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `lease_form.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del modulo cantonale per la pigione iniziale. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[code]`, `filter[name]`, `filter[canton]`, `filter[active]`, `filter[language]`, `filter[date_start]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[delivery]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
