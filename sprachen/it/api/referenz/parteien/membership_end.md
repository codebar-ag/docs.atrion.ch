---
description: "atrion API membership_end (POST /memberships/{id}/end): Termina un'appartenenza a una data con un motivo, facoltativamente con un successore."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_end

`POST /api/atrion/v1/memberships/{id}/end`

Termina un'appartenenza a una data con un motivo, facoltativamente con un successore. L'appartenenza resta nello storico.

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
| `successor` | object |  | Chi subentra dal giorno dopo date_end. Necessario quando la parte scenderebbe altrimenti sotto il suo minimo: ogni parte mantiene almeno un membro, una comunione quanti ne chiede il suo tipo. |
| `successor.contact_id` | uuid | sì | Id del contatto che subentra. |
| `successor.role` | Valore: id o codice (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Ruolo: id o codice; per default il ruolo dell'appartenenza terminata. |
| `successor.share` | number o null |  | Quota da 0 a 1. |
