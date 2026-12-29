---
description: "atrion API privacy_request_verify_identity (POST /privacy_requests/{id}/verify_identity): Registra come è stata verificata l'identità della persona."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_verify_identity

`POST /api/atrion/v1/privacy_requests/{id}/verify_identity`

Registra come è stata verificata l'identità della persona. Solo allora le informazioni vengono create per la richiesta e la richiesta viene chiusa.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `privacy_request_verify_identity` |
| Diritto | atrion_privacy.group_person_export |
| Tipo | scrittura |
| Operazione | `privacy_request.verify_identity` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date |  | Giorno della verifica; predefinito oggi. |
| `identity_check` | string: `id_document`, `known`, `callback`, `login`, `other` | sì | Come è stata verificata l'identità. |
