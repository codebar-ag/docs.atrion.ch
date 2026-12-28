---
description: "atrion API ai_provider_clear_key (POST /ai_providers/{id}/clear_key): Rimuove la chiave di un provider di IA; gli utilizzi che ne hanno bisogno non sono più …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_clear_key

`POST /api/atrion/v1/ai_providers/{id}/clear_key`

Rimuove la chiave di un provider di IA; gli utilizzi che ne hanno bisogno non sono più pronti. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_provider_clear_key` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `ai_provider.clear_key` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
