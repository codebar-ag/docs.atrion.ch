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

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `share` | number |  | Quota corretta. |
| `date_start` | date |  | Inizio corretto. |
| `date_end` | date o null |  | Fine corretta; null la rende di nuovo attuale. |
| `is_lessor` | boolean |  | Locatore corretto. |
| `end_reason` | Valore: id o codice (`sale`, `death`, `divorce`, `left`, `other`) o null |  | Motivo della fine corretto. |
| `correction_note` | string | sì | Perché viene corretto. |
