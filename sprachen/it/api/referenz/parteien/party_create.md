---
description: "atrion API party_create (POST /parties): Crea una parte."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_create

`POST /api/atrion/v1/parties`

Crea una parte. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `party_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `party.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `communications` | Elenco di object |  | L'elenco completo: le voci con id vengono modificate, quelle senza id aggiunte, quelle mancanti archiviate. |
| `bank_accounts` | Elenco di object |  | L'elenco completo: le voci con id vengono modificate, quelle senza id aggiunte, quelle mancanti archiviate. |
| `allow_duplicate` | boolean |  | Creare anche se esiste un possibile duplicato (altrimenti 409 possible-duplicate con i candidati). |
| `members` | Elenco di object |  | Membri di una nuova comunione. |
| `contact_id` | integer |  | Per il tipo persona o azienda: il contatto esistente. Senza di esso viene creato un nuovo contatto da name. |
| `date_start` | date |  | Per persona o azienda: membro dal; predefinito oggi. |
| `name` | string |  | Nome; per una comunione composto dai membri se omesso. |
| `type` | Valore: id o codice (`individual`, `company`, `community`) | sì | Tipo di parte: id o codice di atrion.master.party.type. |
| `subtype` | Valore: id o codice (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `other`) |  | Tipo di comunione: id o codice di atrion.master.community.type; solo per il tipo comunione. |
| `notification_channel` | Valore: id o codice (`post`, `email`, `portal`) |  | Come lettere e comunicazioni raggiungono il contatto. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Lingua di corrispondenza. |
| `street` | string |  | Nome via |
| `house_number` | string |  | Civico |
| `house_number_suffix` | string |  | Per esempio a in 12a. |
| `street2` | string |  | Indirizzo 2 |
| `zip` | string |  | NPA |
| `city` | string |  | Località |
| `canton` | Valore: id o codice |  | Stato |
| `country` | Valore: id o codice |  | Paese: il suo id o il codice ISO 3166, p. es. CH; predefinito CH. |
| `care_of` | string |  | c/o |
| `po_box` | string |  | Numero della casella postale. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_date` | date-time |  | Parte importata il |
