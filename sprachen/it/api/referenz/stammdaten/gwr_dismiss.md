---
description: "atrion API gwr_dismiss (POST /op/gwr.dismiss): Dismisses a GWR proposal of the check list that does not fit; the building or unit stays on the list without …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_dismiss

`POST /api/atrion/v1/op/gwr.dismiss`

Dismisses a GWR proposal of the check list that does not fit; the building or unit stays on the list without proposal until it is looked up again.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `gwr_dismiss` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `gwr.dismiss` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `proposal` | uuid | sì | Id of the proposal, from gwr.missing. |
