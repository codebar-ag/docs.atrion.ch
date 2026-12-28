---
description: "atrion API target_rent_correct (POST /target_rents/{id}/correct): Corregge le date o gli importi di una pigione teorica registrata male, con una nota …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_correct

`POST /api/atrion/v1/target_rents/{id}/correct`

Corregge le date o gli importi di una pigione teorica registrata male, con una nota obbligatoria. Per una nuova pigione da un certo giorno usare target_rent.create.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `target_rent_correct` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `target_rent.correct` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `components` | Elenco di object |  | L'elenco completo delle componenti, ognuna una volta. |
| `correction_note` | string | sì | Perché viene corretto. |
| `date_end` | date o null |  | Ultimo giorno corretto; null lo riapre. |
| `date_start` | date |  | Primo giorno corretto. |
| `note` | string o null |  | Nota corretta; null la rimuove. |
