---
description: "atrion API atrion_user_update (PATCH /atrion_users/{id}): Modifica campi dell'utente."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# atrion_user_update

`PATCH /api/atrion/v1/atrion_users/{id}`

Modifica campi dell'utente. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `atrion_user_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `atrion_user.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `management_units` | Elenco di Valore: id o codice |  | Un atrion User vede solo i mandati di queste amministrazioni. |
| `teams` | Elenco di Valore: id o codice |  | I team di cui l'utente è membro. |
