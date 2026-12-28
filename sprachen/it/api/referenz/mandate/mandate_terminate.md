---
description: "atrion API mandate_terminate (POST /mandates/{id}/terminate): Disdice un mandato attivo: resta attivo fino a date_end."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Disdice un mandato attivo: resta attivo fino a date_end. Solo atrion Administrator.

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
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date | sì | Ultimo giorno dell'amministrazione. |
| `termination_date` | date | sì | Giorno in cui è stata data la disdetta. |
| `termination_reason` | Valore: id o codice (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | sì | Perché il mandato termina: id o codice; unknown per i dati precedenti importati. |
