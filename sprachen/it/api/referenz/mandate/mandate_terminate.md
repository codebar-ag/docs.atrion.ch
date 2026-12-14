---
description: "atrion API mandate_terminate (POST /mandates/{id}/terminate): Disdice un mandato attivo: resta attivo fino a date_end."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Disdice un mandato attivo: resta attivo fino a date_end. Solo atrion Administrator e l'importazione.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `mandate_terminate` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `mandate.terminate` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `termination_date` | date | sì | Giorno in cui è stata data la disdetta. |
| `date_end` | date | sì | Ultimo giorno dell'amministrazione. |
| `termination_reason` | Valore: id o codice (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | sì | Perché il mandato termina: id o codice; unknown per i dati precedenti importati. |
