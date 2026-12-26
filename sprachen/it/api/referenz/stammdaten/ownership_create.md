---
description: "atrion API ownership_create (POST /ownerships): Crea una proprietà."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ownership_create

`POST /api/atrion/v1/ownerships`

Crea una proprietà. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ownership_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `ownership.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `owner` | object | sì | Chi è proprietario: esattamente uno tra party (una parte esistente tramite id o i dati di una nuova persona, azienda o comunione) e contact, che rappresenta la propria parte persona o azienda (trovata o creata). |
| `owner.contact` | object |  | Un contatto esistente (id) o i dati di uno nuovo. |
| `owner.contact.id` | uuid |  | Id di un contatto esistente; da omettere per crearne uno. |
| `owner.contact.name` | string |  | Nome di un'azienda, o nome completo di una persona. |
| `owner.contact.first_name` | string |  | Nome di una persona. |
| `owner.contact.last_name` | string |  | Cognome di una persona. |
| `owner.contact.is_company` | boolean |  | True per un'azienda. |
| `owner.contact.gender` | Valore: id o codice (`male`, `female`, `other`) |  | Sesso di una persona: id o codice. |
| `owner.contact.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `owner.contact.street` | string |  | Via. |
| `owner.contact.house_number` | string |  | Numero civico. |
| `owner.contact.zip` | string |  | NPA. |
| `owner.contact.city` | string |  | Località. |
| `owner.contact.allow_duplicate` | boolean |  | Creare anche se esiste un contatto con lo stesso nome. |
| `owner.party` | object |  | Una parte esistente (id) o i dati di una nuova. |
| `owner.party.id` | uuid |  | Id di una parte esistente; da omettere per crearne una. |
| `owner.party.type` | Valore: id o codice (`individual`, `company`, `community`) |  | Tipo di una nuova parte: id o codice. |
| `owner.party.subtype` | Valore: id o codice (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Tipo di una nuova comunione: id o codice. |
| `owner.party.name` | string |  | Nome; per una comunione composto dai membri se omesso. |
| `owner.party.contact_id` | Valore: id o codice |  | Per il tipo persona o azienda: il contatto esistente. |
| `owner.party.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `owner.party.members` | Elenco di object |  | Membri di una nuova comunione. |
| `owner.party.allow_duplicate` | boolean |  | Creare anche se esiste una comunione con gli stessi membri. |
| `property` | Valore: id o codice | sì | Immobile posseduto: il suo id. |
| `share` | number | sì | Quota come frazione superiore a 0 fino a 1, p. es. 0.5; ogni giorno la somma delle quote è al massimo 1. |
| `date_start` | date |  | Proprietario dal; per default oggi. |
| `is_lessor` | boolean |  | Locatore nei contratti di locazione; al massimo un proprietario ogni giorno. |
| `note` | string |  | Osservazione. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
