---
description: "atrion API document_template_update (PATCH /document_templates/{id}): Modifica campi del modello di documento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_update

`PATCH /api/atrion/v1/document_templates/{id}`

Modifica campi del modello di documento. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_template_update` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `document_template.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `body_de` | string |  | Testo tedesco in HTML. Segnaposto: <span class="o_atrion_placeholder" data-oe-expression="KEY"></span>; paragrafo mostrato solo se KEY ha un valore o è vero: <div class="o_atrion_section" data-oe-expression="KEY">…</div>. Chiavi: document_template.placeholders. |
| `body_en` | string |  | Testo inglese in HTML; se vuoto si usa quello tedesco. |
| `body_fr` | string |  | Testo francese in HTML; se vuoto si usa quello tedesco. |
| `body_it` | string |  | Testo italiano in HTML; se vuoto si usa quello tedesco. |
| `document_type` | Valore: id o codice (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) |  | Tipo dei documenti che ne nascono. |
| `enclosures` | Elenco di Valore: id o codice |  | Allegati che seguono il testo: id di document_enclosure. Il testo li menziona con il segnaposto document.enclosures. |
| `layout` | string: `letter`, `contract`, `list` |  | Layout: letter (lettera), contract (contratto) o list (elenco). |
| `lease_types` | Elenco di Valore: id o codice (`residential`, `commercial`, `parking`, `ancillary`, `agricultural`) |  | Per un modello per contratti: i tipi di contratto per cui viene offerto, per id o codice; vuoto: tutti. |
| `model` | string: `atrion.mandate`, `atrion.property`, `atrion.unit`, `atrion.lease`, `atrion.party` |  | Tipo di record che lo riempie; fisso dopo il rilascio. |
| `name` | string |  | Nome del modello. |
| `subject_de` | string |  | Titolo in tedesco; senza, il nome. |
| `subject_en` | string |  | Titolo in inglese; senza, il nome. |
| `subject_fr` | string |  | Titolo in francese; senza, il nome. |
| `subject_it` | string |  | Titolo in italiano; senza, il nome. |
