---
description: "atrion API document_link (POST /documents/{id}/link): Collega un documento ad altri record del suo mandato, per es. il regolamento della casa di un immobile …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_link

`POST /api/atrion/v1/documents/{id}/link`

Collega un documento ad altri record del suo mandato, per es. il regolamento della casa di un immobile a un oggetto. Il file non viene copiato; il suo tipo di documento deve essere consentito per i record.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_link` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `document.link` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `links` | Elenco di object | sì | Altri record dello stesso mandato. |
