---
description: "atrion API membership_correct (POST /memberships/{id}/correct): Corregge a posteriori date, quota o ruolo di un'appartenenza, con una nota obbligatoria."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_correct

`POST /api/atrion/v1/memberships/{id}/correct`

Corregge a posteriori date, quota o ruolo di un'appartenenza, con una nota obbligatoria.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `membership_correct` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `membership.correct` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `correction_note` | string | sì | Perché i dati vengono corretti. |
| `date_end` | date o null |  | Fine corretta; null la rende di nuovo attuale. |
| `date_start` | date o null |  | Inizio corretto; null: nessuno sa da quando. |
| `end_reason` | Valore: id o codice (`sale`, `death`, `divorce`, `left`, `other`) o null |  | Motivo della fine corretto. |
| `role` | Valore: id o codice (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Ruolo corretto: id o codice di atrion.master.membership.role. |
| `share` | object o null |  | Quota corretta come frazione; null la rimuove. |
