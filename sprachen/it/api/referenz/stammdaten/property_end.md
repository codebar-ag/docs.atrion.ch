---
description: "atrion API property_end (POST /properties/{id}/end): Ends a property in draft or active on a day, with a reason: its occupancy and ownership end the same day."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_end

`POST /api/atrion/v1/properties/{id}/end`

Ends a property in draft or active on a day, with a reason: its occupancy and ownership end the same day. Archive it afterwards. Only atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `property_end` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `property.end` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date | sì | Last day of the management of the property. |
| `reason` | string | sì | Why it ends, e.g. sale or demolition. |
