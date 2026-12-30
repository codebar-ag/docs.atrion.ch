---
description: "atrion API rent_correct (POST /rents/{id}/correct): Corregge una pigione registrata male o ancora provvisoria."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_correct

`POST /api/atrion/v1/rents/{id}/correct`

Corregge una pigione registrata male o ancora provvisoria. Per una nuova pigione da un certo giorno usare rent.create.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `rent_correct` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `rent.correct` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `ancillary_costs` | Elenco di object |  | L'elenco completo delle spese accessorie indicate nel contratto, ciascuna una volta. Solo queste possono essere addebitate. Se il contratto ha un forfait per tutto e non nomina nulla, vale all_costs con flat_rate. |
| `components` | Elenco di object |  | L'elenco completo delle componenti, ognuna una volta. |
| `correction_note` | string | sì | Perché viene corretto. |
| `cost_date` | date o null |  | Livello dei costi: fino a questo giorno la pigione copre l'aumento dei costi. Se omesso, per la prima pigione: quello del giorno del contratto; per una pigione successiva: quello della pigione precedente. Mai proposto per una pigione importata. |
| `cost_date_possible` | date o null |  | Livello dei costi che sarebbe possibile, se diverso. |
| `date_start` | date |  | Primo giorno corretto; la pigione precedente termina il giorno prima. |
| `due_months` | Elenco di integer |  | Mesi in cui la pigione è dovuta, per es. 1, 4, 7 e 10 per ogni trimestre; null: ogni mese. |
| `index_base_month` | date o null |  | Mese il cui indice è di 100 punti. Se omesso: la base su cui l'Ufficio federale di statistica ha pubblicato l'indice di quel mese. |
| `index_base_month_possible` | date o null |  | Base dell'indice che sarebbe possibile; se omessa, come per index_base_month. |
| `index_month` | date o null |  | Mese dell'indice dei prezzi al consumo su cui si basa la pigione: un giorno qualsiasi, restituito come il primo. Se omesso, per la prima pigione: quello del giorno del contratto; per una pigione successiva: quello della pigione precedente. Mai proposto per una pigione importata. |
| `index_month_possible` | date o null |  | Mese dell'indice che sarebbe possibile, se diverso. |
| `index_value` | number o null |  | Indice di quel mese su quella base; se omesso: dal registro (price_index.search). 0: non noto. |
| `index_value_possible` | number o null |  | Indice che sarebbe possibile; se omesso, come per index_value. 0: lo stesso. |
| `is_contested` | boolean |  | Se il conduttore contesta questa pigione. |
| `is_step` | boolean |  | Se il contratto stesso fissa in anticipo questa pigione (pigione scalare). |
| `note` | string o null |  | Nota corretta; null la rimuove. |
| `reason` | string: `initial`, `adjustment`, `correction` |  | Perché vale questa pigione: initial (pigione iniziale), adjustment (adeguamento) o correction (correzione). |
| `reference_rate` | number o null |  | Tasso ipotecario di riferimento in percento su cui si basa la pigione, per es. 1.25; 0: non noto. Se omesso, per la prima pigione: quello del giorno del contratto; per una pigione successiva: quello della pigione precedente. Mai proposto per una pigione importata. |
| `reference_rate_possible` | number o null |  | Tasso di riferimento che sarebbe possibile, se diverso; 0: lo stesso. |
| `reservation` | string o null |  | Ciò che il locatore si riserva, in franchi o in percento della pigione (art. 18 OLAL). |
