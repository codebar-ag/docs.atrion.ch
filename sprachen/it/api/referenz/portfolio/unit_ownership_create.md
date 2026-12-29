---
description: "atrion API unit_ownership_create (POST /unit_ownerships): Crea un proprietario di un oggetto."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_create

`POST /api/atrion/v1/unit_ownerships`

Crea un proprietario di un oggetto. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `unit_ownership_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `unit_ownership.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_start` | date |  | Proprietario dal; per default oggi. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `note` | string |  | Osservazione. |
| `owner` | object | sì | Chi è proprietario: esattamente uno tra party (una parte esistente tramite id o i dati di una nuova persona, azienda o comunione) e contact, che rappresenta la propria parte persona o azienda (trovata o creata). |
| `owner.contact` | object |  | Un contatto esistente (id) o i dati di uno nuovo. |
| `owner.contact.allow_duplicate` | boolean |  | Creare anche se esiste un contatto con lo stesso nome. |
| `owner.contact.city` | string |  | Località. |
| `owner.contact.first_name` | string |  | Nome di una persona. |
| `owner.contact.gender` | Valore: id o codice (`male`, `female`, `other`) |  | Sesso di una persona: id o codice. |
| `owner.contact.house_number` | string |  | Numero civico. |
| `owner.contact.id` | uuid |  | Id di un contatto esistente; da omettere per crearne uno. |
| `owner.contact.is_company` | boolean |  | True per un'azienda. |
| `owner.contact.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `owner.contact.last_name` | string |  | Cognome di una persona. |
| `owner.contact.name` | string |  | Nome di un'azienda, o nome completo di una persona. |
| `owner.contact.street` | string |  | Via. |
| `owner.contact.zip` | string |  | NPA. 4 cifre in Svizzera e nel Liechtenstein, altrove al massimo 10 lettere e cifre, senza contare spazi e trattini. |
| `owner.party` | object |  | Una parte esistente (id) o i dati di una nuova. |
| `owner.party.allow_duplicate` | boolean |  | Creare anche se esiste una comunione con gli stessi membri. |
| `owner.party.community_type` | Valore: id o codice (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Tipo di una nuova comunione: id o codice. |
| `owner.party.contact` | Valore: id o codice |  | Per il tipo persona o azienda: il contatto esistente. |
| `owner.party.date_start` | date o null |  | Per il tipo persona o azienda: il giorno dal quale è il proprio membro; null, anche il valore predefinito: nessuno lo sa, vale per ogni giorno. |
| `owner.party.id` | uuid |  | Id di una parte esistente; da omettere per crearne una. |
| `owner.party.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `owner.party.members` | Elenco di object |  | Membri di una nuova comunione. |
| `owner.party.name` | string |  | Nome; per una comunione composto dai membri se omesso. |
| `owner.party.type` | Valore: id o codice (`individual`, `company`, `community`) |  | Tipo di una nuova parte: id o codice. |
| `owner_occupied` | boolean |  | Il proprietario abita nell'oggetto; false se è affittato ad altri. |
| `share` | object |  | Quota come frazione come nel registro fondiario, per es. un posto auto per 1/12; predefinito 1/1. In ogni giorno la somma delle quote di un oggetto non supera l'intero. |
| `share.denominator` | integer | sì | Numero in basso, per es. 3. |
| `share.numerator` | integer | sì | Numero in alto, per es. 1. |
| `unit` | Valore: id o codice | sì | Oggetto posseduto: il suo id; un oggetto di un immobile il cui mandato è di tipo proprietà per piani. |
