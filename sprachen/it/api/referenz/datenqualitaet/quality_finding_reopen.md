---
description: "atrion API quality_finding_reopen (POST /quality_findings/{id}/reopen): Riattiva un risultato scartato."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_reopen

`POST /api/atrion/v1/quality_findings/{id}/reopen`

Riattiva un risultato scartato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `quality_finding_reopen` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `quality_finding.reopen` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
