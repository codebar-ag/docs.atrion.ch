---
description: "atrion API ai_model_create (POST /ai_models): Crea un modello di IA."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_model_create

`POST /api/atrion/v1/ai_models`

Crea un modello di IA. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_model_create` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `ai_model.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `category` | string: `chat`, `embedding`, `speech`, `transcription`, `image`, `ocr`, `other` |  | A che cosa serve il modello; ricavato dal nome, a meno che qualcuno lo corregga. |
| `name` | string | sì | Nome del modello presso il provider; in Azure Foundry quello del deployment. |
| `provider` | Valore: id o codice | sì | Provider |
| `reasoning` | string: `yes`, `no` |  | Se il modello accetta un livello di ragionamento; null: ricavato dal nome. |
| `token_parameter` | string: `max_tokens`, `max_completion_tokens` |  | Come l'interfaccia chiama il limite della risposta; null: ricavato dal nome. |
| `web_search` | string: `yes`, `no` |  | Se il modello cerca in internet; null: ricavato dal nome. |
