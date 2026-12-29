---
description: "atrion API import_run_finish (POST /import_runs/{id}/finish): Chiude l'importazione dopo l'ultimo record, con il numero di record creati."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_finish

`POST /api/atrion/v1/import_runs/{id}/finish`

Chiude l'importazione dopo l'ultimo record, con il numero di record creati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `import_run_finish` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `import_run.finish` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `counts` | oggetto |  | Numero di record creati per tipo: ``{tipo: numero}``. |
