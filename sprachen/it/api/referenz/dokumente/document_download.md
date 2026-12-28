---
description: "atrion API document_download (POST /documents/{id}/download): Restituisce il file di un documento, la versione attuale o quella generata da atrion, in base64."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_download

`POST /api/atrion/v1/documents/{id}/download`

Restituisce il file di un documento, la versione attuale o quella generata da atrion, in base64. È il file archiviato, mai uno nuovo.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_download` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `document.download` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `original` | boolean |  | True: il file come atrion lo ha generato, anche se la versione attuale è una scansione firmata. |
