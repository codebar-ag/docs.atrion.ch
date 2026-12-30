---
description: "atrion API payment_search (GET /payments): Cerca i pagamenti per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# payment_search

`GET /api/atrion/v1/payments`

Cerca i pagamenti per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `payment_search` |
| Diritto | account.group_account_invoice |
| Tipo | lettura |
| Operazione | `payment.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del pagamento. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `mandate` | query |  | Solo la contabilità del mandato con questo id. |

**Filtri:** `filter[number]`, `filter[direction]`, `filter[state]`, `filter[date]`, `filter[partner]`, `filter[amount]`, `filter[memo][ilike]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
