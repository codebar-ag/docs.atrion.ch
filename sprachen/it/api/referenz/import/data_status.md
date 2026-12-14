---
description: "atrion API data_status (POST /op/data.status): Indica se atrion è in produzione (data.go_live eseguito) e da quando; prima i dati possono essere reimpostati."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_status

`POST /api/atrion/v1/op/data.status`

Indica se atrion è in produzione (data.go_live eseguito) e da quando; prima i dati possono essere reimpostati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `data_status` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `data.status` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
