---
description: "atrion API team_restore (POST /teams/{id}/restore): Ripristina un team archiviato: i suoi membri vedono di nuovo i mandati a cui è assegnato."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_restore

`POST /api/atrion/v1/teams/{id}/restore`

Ripristina un team archiviato: i suoi membri vedono di nuovo i mandati a cui è assegnato. Già attivo: non cambia nulla. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `team_restore` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `team.restore` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
