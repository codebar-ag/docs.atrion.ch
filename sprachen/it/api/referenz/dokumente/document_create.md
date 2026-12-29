---
description: "atrion API document_create (POST /documents): Crea un documento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_create

`POST /api/atrion/v1/documents`

Crea un documento. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `document.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `content` | string |  | Il file in base64. In caso di modifica diventa la nuova versione; le precedenti restano. |
| `date` | date |  | Data del documento; predefinita oggi. |
| `links` | Elenco di object | sì | Record di un mandato a cui appartiene il documento; il primo è il principale. |
| `media_type` | string |  | Tipo di media del file, per es. application/pdf; usato solo se il file stesso non indica che cos'è. |
| `name` | string | sì | Nome del file con la sua estensione, per es. Hausordnung.pdf. |
| `sender` | Valore: id o codice |  | Parte che ha inviato il documento: il suo id. |
| `type` | Valore: id o codice (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) | sì | Tipo di documento: id o codice di atrion.document.type, per es. house_rules. |
| `valid_until` | date |  | Ultimo giorno di validità del documento. |
