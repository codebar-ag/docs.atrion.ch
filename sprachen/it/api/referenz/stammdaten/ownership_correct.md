---
description: "atrion API ownership_correct (POST /ownerships/{id}/correct): Corregge quota, date, locatore o motivo di fine di una proprietà registrata in modo errato, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ownership_correct

`POST /api/atrion/v1/ownerships/{id}/correct`

Corregge quota, date, locatore o motivo di fine di una proprietà registrata in modo errato, con una nota obbligatoria. Le regole di ogni giorno restano valide. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ownership_correct` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `ownership.correct` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `correction_note` | string | sì | Perché viene corretto. |
| `date_end` | date o null |  | Fine corretta; null la rende di nuovo attuale. |
| `date_start` | date |  | Inizio corretto. |
| `end_reason` | Valore: id o codice (`sale`, `death`, `divorce`, `left`, `other`) o null |  | Motivo della fine corretto. |
| `is_lessor` | boolean |  | Locatore corretto. |
| `share` | number |  | Quota corretta. |
