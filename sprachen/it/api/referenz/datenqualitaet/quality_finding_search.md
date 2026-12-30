---
description: "atrion API quality_finding_search (GET /quality_findings): Cerca i risultati per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_search

`GET /api/atrion/v1/quality_findings`

Cerca i risultati per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `quality_finding_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `quality_finding.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del risultato di un controllo dei dati. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `record` | query |  | Solo i risultati di questo record: l'id di un contatto, mandato, immobile, edificio, oggetto o contratto. |

**Filtri:** `filter[check]`, `filter[category]`, `filter[problem]`, `filter[state]`, `filter[next_step]`, `filter[mandate]`, `filter[first_found_at][<]`, `filter[first_found_at][>=]`, `filter[last_found_at][<]`, `filter[last_found_at][>=]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
