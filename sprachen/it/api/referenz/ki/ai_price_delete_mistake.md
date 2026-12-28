---
description: "atrion API ai_price_delete_mistake (POST /ai_prices/{id}/delete_mistake): Elimina definitivamente un prezzo registrato per errore: solo finché nessuna …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_price_delete_mistake

`POST /api/atrion/v1/ai_prices/{id}/delete_mistake`

Elimina definitivamente un prezzo registrato per errore: solo finché nessuna chiamata è stata calcolata con esso. Uno utilizzato si archivia nella sua scheda. Solo un amministratore di sistema.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_price_delete_mistake` |
| Diritto | base.group_system |
| Tipo | scrittura |
| Operazione | `ai_price.delete_mistake` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |
