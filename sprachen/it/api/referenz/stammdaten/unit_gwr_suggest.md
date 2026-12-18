---
description: "atrion API unit_gwr_suggest (POST /buildings/{id}/gwr_suggest): Propone l'EWID degli oggetti di un edificio il cui tipo ha un EWID e che non ne hanno ancora …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_gwr_suggest

`POST /api/atrion/v1/buildings/{id}/gwr_suggest`

Propone l'EWID degli oggetti di un edificio il cui tipo ha un EWID e che non ne hanno ancora uno: le abitazioni del REA per l'EGID dell'edificio sono confrontate con ogni oggetto per piano, locali, superficie (±5 %) e numero dell'abitazione. Una coppia che è l'unica migliore per entrambi con un punteggio di almeno 0.9 viene ripresa con apply (insieme ai numeri d'abitazione vuoti); le altre attendono sulla lista di controllo degli identificativi mancanti. Se il REA non può essere interrogato, nulla viene modificato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `unit_gwr_suggest` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `unit.gwr_suggest` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `apply` | boolean |  | Riprendere ogni EWID che corrisponde chiaramente. |
