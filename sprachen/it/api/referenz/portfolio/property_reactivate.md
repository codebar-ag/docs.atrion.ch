---
description: "atrion API property_reactivate (POST /properties/{id}/reactivate): Annulla la fine di un immobile non archiviato, anche una fine futura: è in bozza o attivo …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_reactivate

`POST /api/atrion/v1/properties/{id}/reactivate`

Annulla la fine di un immobile non archiviato, anche una fine futura: è in bozza o attivo come prima, con proprietà, occupazione e pigioni teoriche, e i contratti consegnati continuano come prima. Il suo mandato deve essere attivo. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `property_reactivate` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `property.reactivate` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
