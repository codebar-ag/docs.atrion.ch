---
description: "atrion API relation_correct (POST /relations/{id}/correct): Corregge a posteriori il tipo o le date di una relazione, con una nota obbligatoria."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_correct

`POST /api/atrion/v1/relations/{id}/correct`

Corregge a posteriori il tipo o le date di una relazione, con una nota obbligatoria.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `relation_correct` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `relation.correct` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `correction_note` | string | sì | Perché i dati vengono corretti. |
| `date_end` | date o null |  | Fine corretta; null la fa decorrere di nuovo. |
| `date_start` | date |  | Inizio corretto. |
| `end_reason` | Valore: id o codice (`lifted`, `revoked`, `death`, `separation`, `other`) o null |  | Motivo della fine corretto. |
| `relation_type` | Valore: id o codice (`deputy`, `guardian`, `parents`, `attorney`, `executor`, `spouse`, `registered_partner`, `life_partner`) |  | Tipo corretto: id o codice di atrion.master.relation.type. |
