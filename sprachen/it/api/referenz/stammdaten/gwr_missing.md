---
description: "atrion API gwr_missing (POST /op/gwr.missing): La lista di controllo degli identificativi REA mancanti: edifici senza EGID e oggetti senza EWID (quando il …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_missing

`POST /api/atrion/v1/op/gwr.missing`

La lista di controllo degli identificativi REA mancanti: edifici senza EGID e oggetti senza EWID (quando il loro tipo ne ha uno) di immobili in bozza o attivi, ciascuno con la sua proposta aperta da building.gwr_lookup o unit.gwr_suggest. Riprendere una proposta con gwr.take, scartarla con gwr.dismiss.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `gwr_missing` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `gwr.missing` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `kind` | string: `egid`, `ewid` |  | Solo edifici (egid) o solo oggetti (ewid). |
| `limit` | integer |  | Al massimo questo numero di voci. |
| `mandate` | uuid |  | Solo questo mandato: il suo id. |
| `offset` | integer |  | Saltare questo numero di voci. |
