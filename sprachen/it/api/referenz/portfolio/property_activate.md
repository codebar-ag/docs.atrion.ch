---
description: "atrion API property_activate (POST /properties/{id}/activate): Attiva un immobile in bozza: il suo mandato è attivo e il suo indirizzo completo."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_activate

`POST /api/atrion/v1/properties/{id}/activate`

Attiva un immobile in bozza: il suo mandato è attivo e il suo indirizzo completo. Restituisce tutti i dati mancanti in una volta. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `property_activate` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `property.activate` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
