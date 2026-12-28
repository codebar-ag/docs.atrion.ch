---
description: "atrion API document_update (PATCH /documents/{id}): Modifica campi del documento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_update

`PATCH /api/atrion/v1/documents/{id}`

Modifica campi del documento. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_update` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `document.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `content` | string |  | Il file in base64. In caso di modifica diventa la nuova versione; le precedenti restano. |
| `date` | date |  | Data del documento; predefinita oggi. |
| `media_type` | string |  | Tipo di media del file, per es. application/pdf; usato solo se il file stesso non indica che cos'è. |
| `name` | string |  | Nome del file con la sua estensione, per es. Hausordnung.pdf. |
| `sender` | Valore: id o codice |  | Parte che ha inviato il documento: il suo id. |
| `type` | Valore: id o codice (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) |  | Tipo di documento: id o codice di atrion.document.type, per es. house_rules. |
| `valid_until` | date |  | Ultimo giorno di validità del documento. |
