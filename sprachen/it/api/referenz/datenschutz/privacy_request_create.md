---
description: "atrion API privacy_request_create (POST /privacy_requests): Crea una richiesta di protezione dei dati."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_create

`POST /api/atrion/v1/privacy_requests`

Crea una richiesta di protezione dei dati. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `privacy_request_create` |
| Diritto | atrion_privacy.group_person_export |
| Tipo | scrittura |
| Operazione | `privacy_request.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, e per un'esecuzione di prova, la richiesta viene eseguita di nuovo. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `contact` | Valore: id o codice | sì | Il contatto che fa la richiesta, una persona o un'azienda. |
| `date_due` | date |  | 30 giorni dopo la ricezione; più tardi solo se la persona ne è stata informata. |
| `date_received` | date |  | Ricevuto il |
| `kind` | string: `access`, `rectification`, `erasure` |  | Che cosa chiede la persona: informazioni, oppure la rettifica o la cancellazione di dati. |
| `note` | string |  | Nota |
| `responsible` | Valore: id o codice |  | Riceve l'attività in scadenza. |
