---
description: "atrion API rent_create (POST /rents): Crea una pigione."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_create

`POST /api/atrion/v1/rents`

Crea una pigione. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `rent_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `rent.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `ancillary_costs` | Elenco di object |  | L'elenco completo delle spese accessorie indicate nel contratto, ciascuna una volta. Solo queste possono essere addebitate. Se il contratto ha un forfait per tutto e non nomina nulla, vale all_costs con flat_rate. |
| `components` | Elenco di object |  | L'elenco completo delle componenti, ognuna una volta. |
| `cost_date` | date |  | Livello dei costi: fino a questo giorno la pigione copre l'aumento dei costi. Se omesso, per la prima pigione: quello del giorno del contratto; per una pigione successiva: quello della pigione precedente. Mai proposto per una pigione importata. |
| `cost_date_possible` | date |  | Livello dei costi che sarebbe possibile, se diverso. |
| `date_start` | date |  | Primo giorno; predefinito oggi, per la prima pigione l'inizio del contratto. La pigione precedente termina il giorno prima. |
| `due_months` | Elenco di integer |  | Mesi in cui la pigione è dovuta, per es. 1, 4, 7 e 10 per ogni trimestre; null: ogni mese. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `index_base_month` | date |  | Mese il cui indice è di 100 punti. Se omesso: la base su cui l'Ufficio federale di statistica ha pubblicato l'indice di quel mese. |
| `index_base_month_possible` | date |  | Base dell'indice che sarebbe possibile; se omessa, come per index_base_month. |
| `index_month` | date |  | Mese dell'indice dei prezzi al consumo su cui si basa la pigione: un giorno qualsiasi, restituito come il primo. Se omesso, per la prima pigione: quello del giorno del contratto; per una pigione successiva: quello della pigione precedente. Mai proposto per una pigione importata. |
| `index_month_possible` | date |  | Mese dell'indice che sarebbe possibile, se diverso. |
| `index_value` | number |  | Indice di quel mese su quella base; se omesso: dal registro (price_index.search). 0: non noto. |
| `index_value_possible` | number |  | Indice che sarebbe possibile; se omesso, come per index_value. 0: lo stesso. |
| `is_contested` | boolean |  | Se il conduttore contesta questa pigione. |
| `is_step` | boolean |  | Se il contratto stesso fissa in anticipo questa pigione (pigione scalare). True per un'ulteriore pigione registrata mentre il contratto è in bozza, salvo indicazione. |
| `lease` | Valore: id o codice | sì | Contratto: il suo id. |
| `note` | string |  | Osservazione. |
| `reason` | string: `initial`, `adjustment`, `correction` |  | Perché vale questa pigione: initial (pigione iniziale), adjustment (adeguamento) o correction (correzione); proposto se omesso. |
| `reference_rate` | number |  | Tasso ipotecario di riferimento in percento su cui si basa la pigione, per es. 1.25; 0: non noto. Se omesso, per la prima pigione: quello del giorno del contratto; per una pigione successiva: quello della pigione precedente. Mai proposto per una pigione importata. |
| `reference_rate_possible` | number |  | Tasso di riferimento che sarebbe possibile, se diverso; 0: lo stesso. |
| `reservation` | string |  | Ciò che il locatore si riserva, in franchi o in percento della pigione (art. 18 OLAL). |
