---
description: "atrion API ai_closing_close (POST /op/ai_closing.close): Chiude un mese: fissa definitivamente il suo utilizzo dell'IA e i costi per la fattura."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_closing_close

`POST /api/atrion/v1/op/ai_closing.close`

Chiude un mese: fissa definitivamente il suo utilizzo dell'IA e i costi per la fattura. Rifiutato finché una chiamata del mese non ha un prezzo; una registrata solo dopo conta nel prossimo mese aperto. Solo un amministratore di sistema.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_closing_close` |
| Diritto | base.group_system |
| Tipo | scrittura |
| Operazione | `ai_closing.close` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `month` | date | sì | Primo giorno del mese da chiudere; il mese è finito. |
