---
description: "atrion API gwr_dismiss (POST /op/gwr.dismiss): Scarta una proposta REA della lista di controllo che non va bene; l'edificio o l'oggetto resta sulla lista …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_dismiss

`POST /api/atrion/v1/op/gwr.dismiss`

Scarta una proposta REA della lista di controllo che non va bene; l'edificio o l'oggetto resta sulla lista senza proposta finché non viene cercato di nuovo.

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
| `proposal` | uuid | sì | Id della proposta, da gwr.missing. |
