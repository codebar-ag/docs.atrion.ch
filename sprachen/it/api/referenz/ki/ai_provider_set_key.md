---
description: "atrion API ai_provider_set_key (POST /ai_providers/{id}/set_key): Imposta o sostituisce la chiave di un provider di IA e verifica subito il provider."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_set_key

`POST /api/atrion/v1/ai_providers/{id}/set_key`

Imposta o sostituisce la chiave di un provider di IA e verifica subito il provider. La chiave viene salvata cifrata e non è più mostrata. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_provider_set_key` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `ai_provider.set_key` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `api_key` | string | sì | Chiave del provider; salvata cifrata, non più mostrata. |
