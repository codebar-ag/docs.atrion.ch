---
description: "atrion API data_go_live (POST /op/data.go_live): Conclude la ripresa dei dati precedenti: una sola volta e in modo irreversibile."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_go_live

`POST /api/atrion/v1/op/data.go_live`

Conclude la ripresa dei dati precedenti: una sola volta e in modo irreversibile. In seguito data.reset e import_run.revert rifiutano. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `data_go_live` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `data.go_live` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `database` | string | sì | Nome del database, come conferma che si intende l'atrion giusto. |
