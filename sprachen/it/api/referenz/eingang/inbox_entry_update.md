---
description: "atrion API inbox_entry_update (PATCH /inbox_entries/{id}): Modifica campi della voce della posta in arrivo."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_update

`PATCH /api/atrion/v1/inbox_entries/{id}`

Modifica campi della voce della posta in arrivo. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `inbox_entry_update` |
| Diritto | atrion_inbox.group_inbox |
| Tipo | scrittura |
| Operazione | `inbox_entry.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `building` | Valore: id o codice |  | Edificio; immobile e mandato ne derivano. |
| `date` | date |  | Data del documento. |
| `document_type` | Valore: id o codice (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) |  | Tipo di documento: id o codice di atrion.document.type, p. es. termination. |
| `mandate` | Valore: id o codice |  | Mandato. |
| `name` | string |  | Nome del file con la sua estensione. In caso di modifica, null fa ricreare il nome ad atrion. |
| `new_version_of` | Valore: id o codice |  | Documento di cui questo file è una nuova versione: viene archiviato lì e non serve altro. |
| `party` | Valore: id o codice |  | Parte a cui appartiene il documento, p. es. il locatario. |
| `property` | Valore: id o codice |  | Immobile; il suo mandato ne deriva. |
| `scope` | string: `mandate`, `property` |  | property o mandate: il documento riguarda l'insieme, anche se il suo tipo di solito richiede un oggetto. |
| `sender` | Valore: id o codice |  | Parte che ha inviato il documento. |
| `unit` | Valore: id o codice |  | Oggetto; edificio, immobile e mandato ne derivano. |
| `valid_until` | date |  | Ultimo giorno di validità del documento. |
