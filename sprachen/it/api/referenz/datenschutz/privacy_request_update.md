---
description: "atrion API privacy_request_update (PATCH /privacy_requests/{id}): Modifica campi della richiesta di protezione dei dati."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_update

`PATCH /api/atrion/v1/privacy_requests/{id}`

Modifica campi della richiesta di protezione dei dati. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `privacy_request_update` |
| Diritto | atrion_privacy.group_person_export |
| Tipo | scrittura |
| Operazione | `privacy_request.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `kind` | string: `access`, `rectification`, `erasure` |  | Che cosa chiede la persona: informazioni, oppure la rettifica o la cancellazione di dati. |
| `contact` | Valore: id o codice |  | Il contatto che fa la richiesta, una persona o un'azienda. |
| `date_received` | date |  | Ricevuto il |
| `date_due` | date |  | 30 giorni dopo la ricezione; più tardi solo se la persona ne è stata informata. |
| `responsible` | Valore: id o codice |  | Riceve l'attività in scadenza. |
| `note` | string |  | Nota |
