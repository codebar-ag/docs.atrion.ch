---
description: "atrion API journal_entry_search (GET /journal_entries): Cerca fatture e registrazioni per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_entry_search

`GET /api/atrion/v1/journal_entries`

Cerca fatture e registrazioni per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `journal_entry_search` |
| Diritto | account.group_account_invoice |
| Tipo | lettura |
| Operazione | `journal_entry.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome della fattura o della registrazione. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `mandate` | query |  | Solo la contabilità del mandato con questo id. |

**Filtri:** `filter[number]`, `filter[kind]`, `filter[state]`, `filter[payment_state]`, `filter[partner]`, `filter[date]`, `filter[invoice_date]`, `filter[date_due]`, `filter[reference]`, `filter[amount_total]`, `filter[amount_open]`, `filter[opening_balances]`, `filter[reversal_of]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
