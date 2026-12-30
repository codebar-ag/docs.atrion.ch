---
description: "atrion API inbox_entry_search (GET /inbox_entries): Cerca le voci della posta in arrivo per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_search

`GET /api/atrion/v1/inbox_entries`

Cerca le voci della posta in arrivo per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `inbox_entry_search` |
| Diritto | atrion_inbox.group_inbox |
| Tipo | lettura |
| Operazione | `inbox_entry.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome, nel nome originale del file, nell'oggetto, nel mittente e nel testo del file. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[name]`, `filter[state]`, `filter[status]`, `filter[source]`, `filter[sender_email]`, `filter[document_type]`, `filter[mandate]`, `filter[property]`, `filter[party]`, `filter[date]`, `filter[filing]`, `filter[corrected]`, `filter[received_at][<]`, `filter[received_at][<=]`, `filter[received_at][>]`, `filter[received_at][>=]`, `filter[active]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
