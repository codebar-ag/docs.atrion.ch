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
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `allow_duplicate` | boolean |  | Creare anche se esiste un possibile duplicato (altrimenti 409 possible-duplicate con i candidati). |
| `bank_accounts` | Elenco di object |  | L'elenco completo: le voci con id vengono modificate, quelle senza id aggiunte, quelle mancanti archiviate. |
| `canton` | Valore: id o codice |  | Stato |
| `care_of` | string |  | c/o |
| `city` | string |  | Località |
| `communications` | Elenco di object |  | L'elenco completo: le voci con id vengono modificate, quelle senza id aggiunte, quelle mancanti archiviate. |
| `community_type` | Valore: id o codice (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Tipo di comunione: id o codice di atrion.master.community.type; solo per il tipo comunione. |
| `contact` | uuid |  | Per il tipo persona o azienda: il contatto esistente. Senza di esso viene creato un nuovo contatto da name. |
| `country` | Valore: id o codice |  | Paese: il suo id o il codice ISO 3166, p. es. CH; predefinito CH. |
| `date_start` | date o null |  | Per una persona o un'azienda: il giorno dal quale è il proprio membro; null, anche il valore predefinito: nessuno lo sa, vale per ogni giorno. |
| `decedent` | Valore: id o codice |  | Per una comunione ereditaria: la persona defunta (contatto); la comunione prende il suo nome. |
| `email` | string |  | Indirizzo e-mail principale del contatto dell'indirizzo, salvato in minuscolo; gli altri in communications. |
| `house_number` | string |  | Civico |
| `house_number_suffix` | string |  | Per esempio a in 12a. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Lingua di corrispondenza. |
| `members` | Elenco di object |  | Membri di una nuova comunione. |
| `name` | string |  | Nome. Una comunione di qualsiasi tipo può riceverne uno: resta quando cambiano i membri o gli indirizzi. Se manca o è null, il nome è formato dal tipo e dai membri attuali, per i comproprietari per piani dall'indirizzo del loro immobile. Una persona o azienda porta il nome del suo contatto: indicalo solo per crearne una senza contact e modificalo presso il contatto. |
| `note` | string |  | Osservazione sulla parte. È salvata sul contatto indirizzo: una comunione ha la propria, una persona o un'azienda la condivide con il suo contatto (note del contatto). |
| `notification_channel` | Valore: id o codice (`post`, `email`, `portal`) |  | Come lettere e comunicazioni raggiungono il contatto. |
| `phone` | string |  | Numero di telefono principale del contatto dell'indirizzo, salvato in E.164; gli altri in communications. |
| `po_box` | string |  | Numero della casella postale. |
| `po_box_only` | boolean |  | True per una casella postale senza numero: nella lettera c'è solo «Casella postale». Con un numero in po_box conta quello. |
| `street` | string |  | Nome via |
| `street2` | string |  | Indirizzo 2 |
| `type` | Valore: id o codice (`individual`, `company`, `community`) | sì | Tipo di parte: ID o codice di atrion.master.party.type. Cambia solo finché la parte non ha membri né mandati. |
| `website` | string |  | Sito web principale del contatto dell'indirizzo; gli altri in communications. |
| `zip` | string |  | NPA. 4 cifre in Svizzera e nel Liechtenstein, altrove al massimo 10 lettere e cifre, senza contare spazi e trattini. |
