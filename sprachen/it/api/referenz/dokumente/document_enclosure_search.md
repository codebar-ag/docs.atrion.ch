---
description: "atrion API document_enclosure_search (GET /document_enclosures): Cerca gli allegati per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_search

`GET /api/atrion/v1/document_enclosures`

Cerca gli allegati per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_enclosure_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `document_enclosure.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome dell'allegato. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[name]`, `filter[edition]`, `filter[language]`, `filter[active]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
