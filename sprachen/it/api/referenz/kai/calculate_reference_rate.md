---
description: "atrion API calculate_reference_rate (POST /op/calculate.reference_rate): Calcola di quanto una pigione netta può aumentare o deve diminuire quando il tasso …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# calculate_reference_rate

`POST /api/atrion/v1/op/calculate.reference_rate`

Calcola di quanto una pigione netta può aumentare o deve diminuire quando il tasso ipotecario di riferimento è cambiato di un passo di 0.25 punti. Per più di un passo nessuna fonte ufficiale indica i tassi: la chiamata viene rifiutata, e va detto. È un solo fattore: gli altri (costi, rincaro, termine, modulo, ciò che modifiche precedenti hanno lasciato aperto) non sono compresi.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `calculate_reference_rate` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `calculate.reference_rate` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `rate_from` | number | sì | Tasso di riferimento su cui si basa la pigione, in per cento. |
| `rate_to` | number | sì | Tasso di riferimento attuale, in per cento. |
| `rent` | number | sì | Pigione netta prima della modifica in franchi, senza spese accessorie. |
