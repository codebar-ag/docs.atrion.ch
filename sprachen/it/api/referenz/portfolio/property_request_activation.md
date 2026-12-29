---
description: "atrion API property_request_activation (POST /properties/{id}/request_activation): Chiede agli amministratori responsabili dei suoi team, altrimenti a …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_request_activation

`POST /api/atrion/v1/properties/{id}/request_activation`

Chiede agli amministratori responsabili dei suoi team, altrimenti a tutti, di verificare e attivare un immobile in bozza: un'attività per ciascuno. Una sola richiesta aperta per persona.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `property_request_activation` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `property.request_activation` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
