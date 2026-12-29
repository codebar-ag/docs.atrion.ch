---
description: "atrion API unit_ownership_correct (POST /unit_ownerships/{id}/correct): Corregge quota, date, motivo della fine o se il proprietario vi abita, di una …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_correct

`POST /api/atrion/v1/unit_ownerships/{id}/correct`

Corregge quota, date, motivo della fine o se il proprietario vi abita, di una proprietà di un oggetto registrata in modo errato, con una nota obbligatoria. Le regole di ogni giorno restano valide.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `unit_ownership_correct` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `unit_ownership.correct` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `correction_note` | string | sì | Perché viene corretto. |
| `date_end` | date o null |  | Fine corretta; null la rende di nuovo attuale. |
| `date_start` | date |  | Inizio corretto. |
| `end_reason` | Valore: id o codice (`sale`, `death`, `divorce`, `left`, `other`) o null |  | Motivo della fine corretto. |
| `owner_occupied` | boolean |  | Corretto: se il proprietario abita nell'oggetto. |
| `share` | object |  | Quota corretta come frazione. |
| `share.denominator` | integer | sì | Numero in basso, per es. 3. |
| `share.numerator` | integer | sì | Numero in alto, per es. 1. |
