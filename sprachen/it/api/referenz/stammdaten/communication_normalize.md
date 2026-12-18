---
description: "atrion API communication_normalize (POST /op/communication.normalize): Formatta e verifica numeri di telefono e indirizzi e-mail esattamente come fa atrion …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# communication_normalize

`POST /api/atrion/v1/op/communication.normalize`

Formatta e verifica numeri di telefono e indirizzi e-mail esattamente come fa atrion quando un contatto li salva: i numeri in E.164 secondo il paese, gli indirizzi e-mail in minuscolo. Non modifica nulla.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `communication_normalize` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `communication.normalize` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `items` | Elenco di object | sì | I valori, al massimo 500. |
