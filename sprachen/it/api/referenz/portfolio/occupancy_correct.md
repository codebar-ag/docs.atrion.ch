---
description: "atrion API occupancy_correct (POST /occupancies/{id}/correct): Corregge motivo, inizio, fine prevista o «disponibile dal» di uno sfitto registrato in modo …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_correct

`POST /api/atrion/v1/occupancies/{id}/correct`

Corregge motivo, inizio, fine prevista o «disponibile dal» di uno sfitto registrato in modo errato, con una nota obbligatoria per il suo storico. Le occupazioni restano senza lacune.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `occupancy_correct` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `occupancy.correct` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `available_from` | date o null |  | «Disponibile dal» corretto; null lo rimuove. |
| `correction_note` | string | sì | Perché l'occupazione viene corretta. |
| `date_start` | date |  | Primo giorno corretto; l'occupazione precedente termina il giorno prima. |
| `planned_end` | date o null |  | Fine prevista corretta; null la rimuove. |
| `vacancy_reason` | Valore: id o codice (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) |  | Motivo corretto: id o codice. |
