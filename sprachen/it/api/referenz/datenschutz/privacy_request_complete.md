---
description: "atrion API privacy_request_complete (POST /privacy_requests/{id}/complete): Chiude una richiesta una volta inviata la risposta."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_complete

`POST /api/atrion/v1/privacy_requests/{id}/complete`

Chiude una richiesta una volta inviata la risposta. Servono un'identità verificata e, secondo il tipo, le informazioni create a tale scopo (contact.data_report con request) o il risultato: una rettifica o una cancellazione indica che cosa è stato fatto; una cancellazione richiede il contatto anonimizzato o dati contrassegnati come contestati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `privacy_request_complete` |
| Diritto | atrion_privacy.group_person_export |
| Tipo | scrittura |
| Operazione | `privacy_request.complete` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date |  | Giorno dell'invio della risposta; predefinito oggi. |
| `result` | string |  | Per una rettifica o una cancellazione: che cosa è stato fatto e che cosa resta per quale motivo. |
| `sent_by` | string: `post`, `registered`, `email`, `portal`, `handed` | sì | Come è stata inviata la risposta. |
