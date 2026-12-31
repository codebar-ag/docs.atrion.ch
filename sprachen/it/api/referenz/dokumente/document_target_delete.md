---
description: "atrion API document_target_delete (POST /document_targets/{id}/delete): Elimina definitivamente un documento richiesto dall'elenco; i documenti presenti …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_target_delete

`POST /api/atrion/v1/document_targets/{id}/delete`

Elimina definitivamente un documento richiesto dall'elenco; i documenti presenti restano. Per sospenderlo soltanto, archivialo. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_target_delete` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `document_target.delete` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |
