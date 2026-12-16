---
description: "atrion API import_run_start (POST /op/import_run.start): Avvia un'esecuzione dell'importatore atrion e restituisce il suo id."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_start

`POST /api/atrion/v1/op/import_run.start`

Avvia un'esecuzione dell'importatore atrion e restituisce il suo id. Inviarlo con ogni lotto dell'esecuzione: l'audit lo annota a ogni scrittura e import_run.revert trova i record creati. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `import_run_start` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `import_run.start` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `kind` | string: `dry_run`, `import` | sì | dry_run quando i lotti sono inviati con dry_run, import quando vengono salvati. |
| `operator` | string |  | Nome della persona che esegue l'importazione nell'importatore. L'audit e l'esecuzione la indicano; l'utente dell'esecuzione resta l'utente tecnico della chiave. |
| `source` | string: `rimo_r5`, `immotop2`, `other` | sì | Sistema precedente da cui provengono i dati. |
