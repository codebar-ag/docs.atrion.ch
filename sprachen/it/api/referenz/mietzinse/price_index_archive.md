---
description: "atrion API price_index_archive (POST /price_indexes/{id}/archive): Archivia un valore dell'indice dei prezzi al consumo."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_archive

`POST /api/atrion/v1/price_indexes/{id}/archive`

Archivia un valore dell'indice dei prezzi al consumo. Il record resta salvato e può essere ripristinato in atrion; nulla viene eliminato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `price_index_archive` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `price_index.archive` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
