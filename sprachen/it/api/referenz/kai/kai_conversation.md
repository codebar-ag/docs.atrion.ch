---
description: "atrion API kai_conversation (POST /op/kai.conversation): Legge una delle conversazioni proprie della persona con Kai: ogni domanda con la sua risposta, le …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_conversation

`POST /api/atrion/v1/op/kai.conversation`

Legge una delle conversazioni proprie della persona con Kai: ogni domanda con la sua risposta, le sue fonti, le affermazioni senza fonte e il cantone delle regole. È anche il modo per ottenere una risposta che non si è attesa.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `kai_conversation` |
| Diritto | atrion_kai.group_kai |
| Tipo | lettura |
| Operazione | `kai.conversation` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | uuid | sì | Id della conversazione. |
