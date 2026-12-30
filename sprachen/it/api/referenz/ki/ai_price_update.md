---
description: "atrion API ai_price_update (PATCH /ai_prices/{id}): Modifica campi del prezzo dell'IA."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_price_update

`PATCH /api/atrion/v1/ai_prices/{id}`

Modifica campi del prezzo dell'IA. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_price_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `ai_price.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `cache_read_price` | number |  | Un milione di token letti dalla cache, nella valuta. Se manca in un nuovo prezzo, vale quello della domanda. |
| `cache_write_price` | number |  | Un milione di token scritti nella cache, nella valuta. Se manca in un nuovo prezzo, vale quello della domanda. |
| `chf_rate` | number |  | Quanto costa in CHF un'unità della valuta. Un nuovo prezzo ne ha bisogno, tranne in CHF, dove è 1. |
| `currency` | string: `CHF`, `USD`, `EUR` |  | Valuta dei prezzi. Se manca in un nuovo prezzo, vale USD. |
| `date_start` | date |  | Primo giorno di validità del prezzo. Se manca in un nuovo prezzo, vale oggi. |
| `input_price` | number |  | Un milione di token della domanda, nella valuta. |
| `markup_percent` | number |  | Supplemento sul prezzo del provider, in percento. Se manca in un nuovo prezzo, vale quello delle impostazioni. |
| `model` | string |  | Nome del modello, come figura nelle chiamate (ai_usage.search). |
| `output_price` | number |  | Un milione di token della risposta, nella valuta. |
| `page_price` | number |  | 1000 pagine, nella valuta, per un modello che fattura a pagina. |
| `provider` | Valore: id o codice |  | Provider |
