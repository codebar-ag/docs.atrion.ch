---
description: "atrion API ai_usage_calculate_costs (POST /op/ai_usage.calculate_costs): Calcola i costi delle chiamate che non ne hanno (cost_state missing) e per le quali …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_calculate_costs

`POST /api/atrion/v1/op/ai_usage.calculate_costs`

Calcola i costi delle chiamate che non ne hanno (cost_state missing) e per le quali il listino ha ora un prezzo. I costi già presenti non cambiano mai. Solo un amministratore di sistema.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_usage_calculate_costs` |
| Diritto | base.group_system |
| Tipo | scrittura |
| Operazione | `ai_usage.calculate_costs` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
