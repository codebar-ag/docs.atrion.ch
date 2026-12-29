---
description: "atrion API quality_check_run (POST /quality_checks/{id}/run): Esegue un controllo dei dati, anche disattivato."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_check_run

`POST /api/atrion/v1/quality_checks/{id}/run`

Esegue un controllo dei dati, anche disattivato. I suoi risultati si trovano poi in quality_finding.search; un errore resta in last_error del controllo. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `quality_check_run` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `quality_check.run` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `background` | boolean |  | Esegue entro i prossimi minuti; fino ad allora run_requested è true. False: esegue subito e risponde alla fine; un controllo che interroga un registro online funziona comunque in background. |
