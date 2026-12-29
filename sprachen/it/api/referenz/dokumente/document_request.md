---
description: "atrion API document_request (POST /op/document.request): Richiede per e-mail a un contatto un documento mancante."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_request

`POST /api/atrion/v1/op/document.request`

Richiede per e-mail a un contatto un documento mancante. Il contatto lo carica tramite un link; viene poi archiviato nel record con il suo tipo. atrion invia un promemoria prima della scadenza.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_request` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `document.request` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `contact` | uuid | sì | Contatto a cui si invia la richiesta per e-mail. |
| `days` | integer |  | Giorni fino al termine; predefinito 14. |
| `message` | string |  | Una nota nell'e-mail; l'HTML semplice viene mantenuto. |
| `name` | string |  | Come l'e-mail chiama il documento; per impostazione predefinita il suo tipo e il record. |
| `record` | object | sì | Il mandato, l'immobile o l'oggetto a cui manca il documento. |
| `record.id` | uuid | sì | Id del record. |
| `record.type` | string: `mandate`, `property`, `building`, `unit`, `lease`, `party` | sì | Tipo di record. |
| `type` | Valore: id o codice | sì | Tipo di documento, uno di quelli di document.missing. |
