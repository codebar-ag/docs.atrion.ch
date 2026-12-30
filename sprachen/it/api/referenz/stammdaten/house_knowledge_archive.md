---
description: "atrion API house_knowledge_archive (POST /house_knowledge/{id}/archive): Archivia un testo delle regole interne."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# house_knowledge_archive

`POST /api/atrion/v1/house_knowledge/{id}/archive`

Archivia un testo delle regole interne. Il record resta salvato e può essere ripristinato in atrion; nulla viene eliminato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `house_knowledge_archive` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `house_knowledge.archive` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
