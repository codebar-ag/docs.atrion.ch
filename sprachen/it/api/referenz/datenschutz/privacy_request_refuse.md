---
description: "atrion API privacy_request_refuse (POST /privacy_requests/{id}/refuse): Rifiuta una richiesta aperta con un motivo, per esempio senza prova dell'identità."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_refuse

`POST /api/atrion/v1/privacy_requests/{id}/refuse`

Rifiuta una richiesta aperta con un motivo, per esempio senza prova dell'identità. Il motivo deve essere comunicato alla persona (art. 26 LPD).

| Proprietà | Valore |
|---|---|
| Strumento MCP | `privacy_request_refuse` |
| Diritto | atrion_privacy.group_person_export |
| Tipo | scrittura |
| Operazione | `privacy_request.refuse` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `reason` | string | sì | Perché la richiesta viene rifiutata. |
