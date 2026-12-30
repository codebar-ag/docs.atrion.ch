---
description: "atrion API document_target_update (PATCH /document_targets/{id}): Modifica campi del documento richiesto."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_target_update

`PATCH /api/atrion/v1/document_targets/{id}`

Modifica campi del documento richiesto. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_target_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `document_target.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `kind` | string: `mandate`, `property`, `unit` |  | Tipo di record che deve avere il documento: mandato, immobile o oggetto. |
| `notice_days` | integer |  | Giorni prima della fine della validità a partire dai quali il documento è considerato in scadenza; predefinito 60. |
| `type` | Valore: id o codice (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) |  | Tipo di documento: id o codice di atrion.document.type, p. es. insurance. |
