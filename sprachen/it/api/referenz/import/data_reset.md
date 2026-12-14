---
description: "atrion API data_reset (POST /op/data.reset): Elimina tutti i dati aziendali di atrion prima della messa in produzione: appartenenze, mandati con la loro …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_reset

`POST /api/atrion/v1/op/data.reset`

Elimina tutti i dati aziendali di atrion prima della messa in produzione: appartenenze, mandati con la loro società, parti, contatti con indirizzi, comunicazioni e conti bancari, nonché le amministrazioni e i rami portati dall'importazione. La numerazione ricomincia. Utenti, impostazioni, client API, contatti Odoo e l'audit restano. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `data_reset` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `data.reset` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `database` | string | sì | Nome del database, come conferma che si intende l'atrion giusto. |
