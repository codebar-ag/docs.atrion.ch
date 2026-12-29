---
description: "atrion API property_archive (POST /properties/{id}/archive): Archivia un immobile."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_archive

`POST /api/atrion/v1/properties/{id}/archive`

Archivia un immobile. Il record resta salvato, nulla viene eliminato, ma non può essere ripristinato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `property_archive` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `property.archive` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
