---
description: "atrion API mandate_delete_mistake (POST /mandates/{id}/delete_mistake): Elimina definitivamente un mandato registrato per errore: solo una bozza senza …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_delete_mistake

`POST /api/atrion/v1/mandates/{id}/delete_mistake`

Elimina definitivamente un mandato registrato per errore: solo una bozza senza immobili né documenti; la sua azienda resta, archiviata. Ciò che è stato vero una volta viene invece archiviato o terminato. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `mandate_delete_mistake` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `mandate.delete_mistake` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |
