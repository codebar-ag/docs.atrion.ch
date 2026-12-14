---
description: "atrion API membership_end (POST /memberships/{id}/end): Termina un'appartenenza a una data con un motivo."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_end

`POST /api/atrion/v1/memberships/{id}/end`

Termina un'appartenenza a una data con un motivo. L'appartenenza resta nella cronologia.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `membership_end` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `membership.end` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date | sì | Ultimo giorno dell'appartenenza. |
| `end_reason` | Valore: id o codice (`sale`, `death`, `divorce`, `left`, `other`) | sì | Perché termina: id o codice di atrion.master.membership.end.reason. |
