---
description: "atrion API import_run_start (POST /import_runs/start): Annuncia l'importazione di questa istanza prima del primo record."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_start

`POST /api/atrion/v1/import_runs/start`

Annuncia l'importazione di questa istanza prima del primo record. Una seconda importazione viene rifiutata.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `import_run_start` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `import_run.start` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `importer_version` | string |  | Versione del programma che importa. |
| `source` | string: `rimo_r5`, `immotop2`, `other` | sì | Sistema precedente da cui provengono i dati. |
