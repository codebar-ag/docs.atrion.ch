---
description: "atrion API rent_set_definitive (POST /rents/{id}/set_definitive): Rende definitiva una pigione provvisoria."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_set_definitive

`POST /api/atrion/v1/rents/{id}/set_definitive`

Rende definitiva una pigione provvisoria. Le spese accessorie devono allora essere indicate una per una; poi la pigione cambia solo con una nota che ne spiega il motivo (rent.correct).

| Proprietà | Valore |
|---|---|
| Strumento MCP | `rent_set_definitive` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `rent.set_definitive` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
