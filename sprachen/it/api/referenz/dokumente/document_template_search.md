---
description: "atrion API document_template_search (GET /document_templates): Cerca i modelli di documenti per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_search

`GET /api/atrion/v1/document_templates`

Cerca i modelli di documenti per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_template_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `document_template.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del modello di documento. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `released` | query |  | True: solo i modelli da cui si possono creare documenti. |

**Filtri:** `filter[name]`, `filter[document_type]`, `filter[layout]`, `filter[model]`, `filter[state]`, `filter[active]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
