---
description: "atrion API ai_provider_use_for_fitting (POST /ai_providers/{id}/use_for_fitting): Sceglie il provider di IA per ogni utilizzo senza provider che può servire."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_use_for_fitting

`POST /api/atrion/v1/ai_providers/{id}/use_for_fitting`

Sceglie il provider di IA per ogni utilizzo senza provider che può servire. Un utilizzo in cui atrion chiede da solo resta escluso: il suo provider si sceglie con ai_use.update. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_provider_use_for_fitting` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `ai_provider.use_for_fitting` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
