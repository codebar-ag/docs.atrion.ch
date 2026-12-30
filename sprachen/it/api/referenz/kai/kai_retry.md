---
description: "atrion API kai_retry (POST /op/kai.retry): Pone di nuovo le domande di una conversazione a cui Kai non ha potuto rispondere, senza attendere: la risposta si …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_retry

`POST /api/atrion/v1/op/kai.retry`

Pone di nuovo le domande di una conversazione a cui Kai non ha potuto rispondere, senza attendere: la risposta si legge con kai.conversation.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `kai_retry` |
| Diritto | atrion_kai.group_kai |
| Tipo | scrittura |
| Operazione | `kai.retry` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | uuid | sì | Id della conversazione. |
