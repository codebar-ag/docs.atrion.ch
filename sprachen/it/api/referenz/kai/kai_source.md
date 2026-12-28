---
description: "atrion API kai_source (POST /op/kai.source): Mostra una fonte di Kai: da dove viene, la data, cosa è cambiato da allora nella legge e brevi citazioni dei …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_source

`POST /api/atrion/v1/op/kai.source`

Mostra una fonte di Kai: da dove viene, la data, cosa è cambiato da allora nella legge e brevi citazioni dei suoi passaggi. Il testo completo è nell'originale.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `kai_source` |
| Diritto | atrion_kai.group_kai |
| Tipo | lettura |
| Operazione | `kai.source` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | integer | sì | Numero della fonte. |
| `text` | string |  | Solo passaggi con queste parole. |
