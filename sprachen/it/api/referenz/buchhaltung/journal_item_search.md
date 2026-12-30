---
description: "atrion API journal_item_search (GET /journal_items): Cerca le righe di registrazione per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_item_search

`GET /api/atrion/v1/journal_items`

Cerca le righe di registrazione per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `journal_item_search` |
| Diritto | account.group_account_invoice |
| Tipo | lettura |
| Operazione | `journal_item.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome della riga di registrazione. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `mandate` | query |  | Solo la contabilità del mandato con questo id. |

**Filtri:** `filter[entry]`, `filter[state]`, `filter[date]`, `filter[label][ilike]`, `filter[account]`, `filter[partner]`, `filter[debit]`, `filter[credit]`, `filter[date_due]`, `filter[reconciled]`, `filter[property]`, `filter[lease]`, `filter[unit_ownership]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
