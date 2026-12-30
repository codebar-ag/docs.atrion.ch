---
description: "atrion API calculate_inflation (POST /op/calculate.inflation): Calcola di quanto una pigione netta non indicizzata può aumentare per compensare il rincaro: …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# calculate_inflation

`POST /api/atrion/v1/op/calculate.inflation`

Calcola di quanto una pigione netta non indicizzata può aumentare per compensare il rincaro: al massimo il 40 per cento dell'aumento dell'indice dei prezzi al consumo, ripreso dal registro. È un solo fattore: gli altri (costi, rincaro, termine, modulo, ciò che modifiche precedenti hanno lasciato aperto) non sono compresi.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `calculate_inflation` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `calculate.inflation` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `base_month` | date |  | Il mese il cui indice è 100 punti, come nel contratto; predefinito: una base comune ai due mesi. |
| `month_from` | date | sì | Un giorno qualsiasi del mese sul cui indice si basa la pigione. |
| `month_to` | date | sì | Un giorno qualsiasi del mese il cui indice conta ora. |
| `rent` | number | sì | Pigione netta prima della modifica in franchi, senza spese accessorie. |
