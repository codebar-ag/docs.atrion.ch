---
description: "atrion API inbox_rule_update (PATCH /inbox_rules/{id}): Modifica campi della regola della posta in arrivo."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_rule_update

`PATCH /api/atrion/v1/inbox_rules/{id}`

Modifica campi della regola della posta in arrivo. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `inbox_rule_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `inbox_rule.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `filing` | string: `check`, `auto` |  | check: archivia sempre una persona; auto: atrion archivia da solo se tutto è univoco. |
| `task` | string |  | Che cosa c'è da fare in seguito. |
| `task_user` | Valore: id o codice |  | Chi riceve un compito a ogni documento archiviato. |
