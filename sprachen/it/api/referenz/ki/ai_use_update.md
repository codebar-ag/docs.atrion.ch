---
description: "atrion API ai_use_update (PATCH /ai_uses/{id}): Modifica campi dell'utilizzo dell'IA."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_use_update

`PATCH /api/atrion/v1/ai_uses/{id}`

Modifica campi dell'utilizzo dell'IA. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_use_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `ai_use.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `provider` | Valore: id o codice |  | Provider |
| `model` | string |  | Modello proprio dell'utilizzo; vuoto: il modello del provider. |
| `daily_limit` | integer |  | Quante volte al giorno al massimo atrion interroga il provider, per un utilizzo con by_atrion. |
| `active` | boolean |  | Attivo |
