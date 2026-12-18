---
description: "atrion API unit_create_many (POST /op/unit.create_many): Creates up to 500 units in one go, all or none, e.g."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_create_many

`POST /api/atrion/v1/op/unit.create_many`

Creates up to 500 units in one go, all or none, e.g. a new building with its apartments and parking spaces. Numbers left out continue per property.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `unit_create_many` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `unit.create_many` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `units` | Elenco di object | sì | Up to 500 units, each as for unit.create. |
