---
description: "atrion API ai_use_update (PATCH /ai_uses/{id}): Modifica campi dell'utilizzo dell'IA."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_use_update

`PATCH /api/atrion/v1/ai_uses/{id}`

Modifica campi dell'utilizzo dell'IA. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | solo REST |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `ai_use.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `daily_limit` | integer |  | Quante volte al giorno al massimo atrion interroga il provider, per i client (ai.ask) e per sé. Un giorno è un giorno in Svizzera. |
| `daily_pages` | integer |  | Dopo questo numero di pagine lette da un provider, atrion non ne invia più in quel giorno; 0: nessun limite. |
| `daily_tokens` | integer |  | Dopo questo numero di token di domande e risposte, atrion non chiede più in quel giorno; 0: nessun limite. |
| `model` | string |  | Modello proprio dell'utilizzo; vuoto: il modello del provider. |
| `provider` | Valore: id o codice |  | Provider |
| `sequence` | integer |  | Posizione nell'elenco degli utilizzi. |
