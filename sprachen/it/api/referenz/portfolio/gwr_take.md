---
description: "atrion API gwr_take (POST /op/gwr.take): Riprende una proposta REA della lista di controllo: per un edificio EGID, anno di costruzione e piani come …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_take

`POST /api/atrion/v1/op/gwr.take`

Riprende una proposta REA della lista di controllo: per un edificio EGID, anno di costruzione e piani come building.gwr_lookup, per un oggetto l'EWID e i suoi numeri d'abitazione vuoti come unit.gwr_suggest. Senza choice viene ripreso il miglior candidato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `gwr_take` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `gwr.take` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `choice` | integer |  | L'EGID o l'EWID da riprendere tra i candidati; per default il migliore. |
| `proposal` | uuid | sì | Id della proposta, da gwr.missing. |
