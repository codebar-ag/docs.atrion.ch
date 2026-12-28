---
description: "atrion API kai_ask (POST /op/kai.ask): Chiede a Kai, l'esperto della gestione immobiliare svizzera."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_ask

`POST /api/atrion/v1/op/kai.ask`

Chiede a Kai, l'esperto della gestione immobiliare svizzera. Kai risponde in base al proprio sapere, ai dati di atrion che la persona vede e a internet, e indica la fonte di ogni affermazione. La domanda va al provider di IA di Kai; resta presso la persona che l'ha posta e nel registro di audit. Per rispondere direttamente dai passaggi, usa kai.search.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `kai_ask` |
| Diritto | atrion_kai.group_kai |
| Tipo | scrittura |
| Operazione | `kai.ask` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `conversation` | uuid |  | Conversazione a cui si collega questa domanda. |
| `text` | string | sì | La domanda. |
