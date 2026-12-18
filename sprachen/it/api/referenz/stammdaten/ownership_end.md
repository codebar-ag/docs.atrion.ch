---
description: "atrion API ownership_end (POST /ownerships/{id}/end): Ends an ownership on a day with a reason, for a sale or an inheritance, optionally with the successor …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ownership_end

`POST /api/atrion/v1/ownerships/{id}/end`

Ends an ownership on a day with a reason, for a sale or an inheritance, optionally with the successor from the next day. It stays in the history.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ownership_end` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `ownership.end` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date | sì | Last day of the ownership. |
| `end_reason` | Valore: id o codice (`sale`, `death`, `divorce`, `left`, `other`) | sì | Why it ends: id or code, e.g. sale or death. |
| `successor` | object |  | Buyer or heirs, owners from the day after date_end, in the same step. |
| `successor.is_lessor` | boolean |  | Lessor; default as the ended ownership. |
| `successor.owner` | object | sì | Who owns from the next day, given as for ownership.create. |
| `successor.owner.contact` | object |  | Un contatto esistente (id) o i dati di uno nuovo. |
| `successor.owner.contact.allow_duplicate` | boolean |  | Creare anche se esiste un contatto con lo stesso nome. |
| `successor.owner.contact.city` | string |  | Località. |
| `successor.owner.contact.first_name` | string |  | Nome di una persona. |
| `successor.owner.contact.gender` | Valore: id o codice (`male`, `female`, `other`) |  | Sesso di una persona: id o codice. |
| `successor.owner.contact.house_number` | string |  | Numero civico. |
| `successor.owner.contact.id` | uuid |  | Id di un contatto esistente; da omettere per crearne uno. |
| `successor.owner.contact.is_company` | boolean |  | True per un'azienda. |
| `successor.owner.contact.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `successor.owner.contact.last_name` | string |  | Cognome di una persona. |
| `successor.owner.contact.name` | string |  | Nome di un'azienda, o nome completo di una persona. |
| `successor.owner.contact.street` | string |  | Via. |
| `successor.owner.contact.zip` | string |  | NPA. |
| `successor.owner.party` | object |  | Una parte esistente (id) o i dati di una nuova. |
| `successor.owner.party.allow_duplicate` | boolean |  | Creare anche se esiste una comunione con gli stessi membri. |
| `successor.owner.party.contact_id` | Valore: id o codice |  | Per il tipo persona o azienda: il contatto esistente. |
| `successor.owner.party.id` | uuid |  | Id di una parte esistente; da omettere per crearne una. |
| `successor.owner.party.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `successor.owner.party.members` | Elenco di object |  | Membri di una nuova comunione. |
| `successor.owner.party.name` | string |  | Nome; per una comunione composto dai membri se omesso. |
| `successor.owner.party.subtype` | Valore: id o codice (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Tipo di una nuova comunione: id o codice. |
| `successor.owner.party.type` | Valore: id o codice (`individual`, `company`, `community`) |  | Tipo di una nuova parte: id o codice. |
| `successor.share` | number o null |  | Share; default the ended share. |
