---
description: "atrion API import_run_revert (POST /import_runs/{id}/revert): Elimina i record creati da un'esecuzione di importazione (appartenenze, mandati con la loro …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_revert

`POST /api/atrion/v1/import_runs/{id}/revert`

Elimina i record creati da un'esecuzione di importazione (appartenenze, mandati con la loro società, parti, impostazioni, comunicazioni, conti bancari, indirizzi, contatti), in ordine di caricamento inverso. I record che l'esecuzione ha solo modificato restano. Solo prima della messa in produzione; solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `import_run_revert` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `import_run.revert` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
