---
description: "atrion API master_industry_update (PATCH /master_industries/{id}): Modifica campi del ramo o della professione."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_industry_update

`PATCH /api/atrion/v1/master_industries/{id}`

Modifica campi del ramo o della professione. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `master_industry_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `master_industry.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `code` | string |  | Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. |
| `name` | string |  | Nome |
| `sequence` | integer |  | Sequenza |
