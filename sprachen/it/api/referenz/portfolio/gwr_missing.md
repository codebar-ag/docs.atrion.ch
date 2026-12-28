---
description: "atrion API gwr_missing (POST /op/gwr.missing): La lista di controllo degli identificativi REA mancanti: edifici senza EGID e oggetti senza EWID (quando il …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_missing

`POST /api/atrion/v1/op/gwr.missing`

L'elenco di controllo degli identificativi REA mancanti: edifici senza EGID e oggetti senza EWID (se il loro tipo ne ha uno) di immobili in bozza o attivi, ciascuno con la proposta aperta di building.gwr_lookup o unit.gwr_suggest. gwr.take accetta una proposta, quality_finding.ignore la scarta.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `gwr_missing` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `gwr.missing` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `cursor` | string |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `kind` | string: `egid`, `ewid` |  | Solo edifici (egid) o solo oggetti (ewid). |
| `limit` | integer |  | Voci per pagina, al massimo 200. |
| `mandate` | uuid |  | Solo questo mandato: il suo id. |
