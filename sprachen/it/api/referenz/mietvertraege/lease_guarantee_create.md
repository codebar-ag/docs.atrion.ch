---
description: "atrion API lease_guarantee_create (POST /lease_guarantees): Crea una fideiussione di un contratto."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_create

`POST /api/atrion/v1/lease_guarantees`

Crea una fideiussione di un contratto. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_guarantee_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease_guarantee.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `guarantor` | object | sì | Chi garantisce: esattamente uno tra party (una esistente per id o i dati di una nuova) e contact, che rappresenta la propria parte. Né il conduttore né un suo membro solidalmente responsabile. |
| `guarantor.contact` | object |  | Un contatto esistente (id) o i dati di uno nuovo. |
| `guarantor.contact.id` | uuid |  | Id di un contatto esistente; da omettere per crearne uno. |
| `guarantor.contact.name` | string |  | Nome di un'azienda, o nome completo di una persona. |
| `guarantor.contact.first_name` | string |  | Nome di una persona. |
| `guarantor.contact.last_name` | string |  | Cognome di una persona. |
| `guarantor.contact.is_company` | boolean |  | True per un'azienda. |
| `guarantor.contact.gender` | Valore: id o codice (`male`, `female`, `other`) |  | Sesso di una persona: id o codice. |
| `guarantor.contact.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `guarantor.contact.street` | string |  | Via. |
| `guarantor.contact.house_number` | string |  | Numero civico. |
| `guarantor.contact.zip` | string |  | NPA. |
| `guarantor.contact.city` | string |  | Località. |
| `guarantor.contact.allow_duplicate` | boolean |  | Creare anche se esiste un contatto con lo stesso nome. |
| `guarantor.party` | object |  | Una parte esistente (id) o i dati di una nuova. |
| `guarantor.party.id` | uuid |  | Id di una parte esistente; da omettere per crearne una. |
| `guarantor.party.type` | Valore: id o codice (`individual`, `company`, `community`) |  | Tipo di una nuova parte: id o codice. |
| `guarantor.party.subtype` | Valore: id o codice (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Tipo di una nuova comunione: id o codice. |
| `guarantor.party.name` | string |  | Nome; per una comunione composto dai membri se omesso. |
| `guarantor.party.contact_id` | Valore: id o codice |  | Per il tipo persona o azienda: il contatto esistente. |
| `guarantor.party.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `guarantor.party.members` | Elenco di object |  | Membri di una nuova comunione. |
| `guarantor.party.allow_duplicate` | boolean |  | Creare anche se esiste una comunione con gli stessi membri. |
| `lease` | Valore: id o codice | sì | Contratto: il suo id. |
| `amount` | number |  | Fino a quale importo in CHF; 0 se non è concordato alcun importo. |
| `date_start` | date |  | Primo giorno; predefinito l'inizio del contratto. |
| `date_end` | date |  | Ultimo giorno; null finché è aperta. |
| `note` | string |  | Osservazione. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
