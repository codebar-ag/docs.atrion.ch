---
description: "atrion API mandate_bank_account_search (GET /mandate_bank_accounts): Cerca i conti bancari dei mandati per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_bank_account_search

`GET /api/atrion/v1/mandate_bank_accounts`

Cerca i conti bancari dei mandati per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `mandate_bank_account_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `mandate_bank_account.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del conto bancario di un mandato. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[confirmed]`, `filter[date_end][is_null]`, `filter[date_end][<]`, `filter[date_end][>=]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
