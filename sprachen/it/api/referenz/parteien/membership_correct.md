---
description: "atrion API membership_correct (POST /memberships/{id}/correct): Corregge a posteriori date, quota o ruolo di un'appartenenza, con una nota obbligatoria."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_correct

`POST /api/atrion/v1/memberships/{id}/correct`

Corregge a posteriori date, quota o ruolo di un'appartenenza, con una nota obbligatoria. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `membership_correct` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `membership.correct` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `correction_note` | string | sì | Perché i dati vengono corretti. |
| `date_end` | date o null |  | Fine corretta; null la rende di nuovo attuale. |
| `date_start` | date |  | Inizio corretto. |
| `end_reason` | Valore: id o codice (`sale`, `death`, `divorce`, `left`, `other`) o null |  | Motivo della fine corretto. |
| `role` | Valore: id o codice (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Ruolo corretto: id o codice di atrion.master.membership.role. |
| `share` | number o null |  | Quota corretta. |
