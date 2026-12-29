---
description: "atrion API document_enclosure_archive (POST /document_enclosures/{id}/archive): Archivia un allegato."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_archive

`POST /api/atrion/v1/document_enclosures/{id}/archive`

Archivia un allegato. Il record resta salvato e può essere ripristinato in atrion; nulla viene eliminato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_enclosure_archive` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `document_enclosure.archive` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
