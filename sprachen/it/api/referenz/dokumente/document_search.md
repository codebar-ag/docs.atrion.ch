---
description: "atrion API document_search (GET /documents): Cerca i documenti per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_search

`GET /api/atrion/v1/documents`

Cerca i documenti per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `document.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome, nel testo del file, nel riferimento, nel tipo, nel mittente e nei record. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `record` | query |  | Solo i documenti di questo record e di ciò che ne dipende, per es. di un immobile con i suoi oggetti. |

**Filtri:** `filter[reference]`, `filter[name]`, `filter[type]`, `filter[origin]`, `filter[signed]`, `filter[date]`, `filter[valid_until][is_null]`, `filter[valid_until][<]`, `filter[valid_until][<=]`, `filter[valid_until][>]`, `filter[valid_until][>=]`, `filter[sender]`, `filter[retain_until][is_null]`, `filter[retain_until][<]`, `filter[retain_until][>=]`, `filter[active]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
