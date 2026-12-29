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
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `amount` | number |  | Fino a quale importo in CHF; 0 se non è concordato alcun importo. |
| `date_end` | date |  | Ultimo giorno; null finché è aperta. |
| `date_start` | date |  | Primo giorno; predefinito l'inizio del contratto. |
| `end_reason` | Valore: id o codice (`agreed`, `lease_ended`, `replaced`, `released`, `death`, `other`) |  | Perché termina o è terminata: id o codice di atrion.master.guarantee.end.reason; con date_end il predefinito è agreed. |
| `guarantor` | object | sì | Chi garantisce: esattamente uno tra party (una esistente per id o i dati di una nuova) e contact, che rappresenta la propria parte. Né il conduttore né un suo membro solidalmente responsabile. |
| `guarantor.contact` | object |  | Un contatto esistente (id) o i dati di uno nuovo. |
| `guarantor.contact.allow_duplicate` | boolean |  | Creare anche se esiste un contatto con lo stesso nome. |
| `guarantor.contact.city` | string |  | Località. |
| `guarantor.contact.first_name` | string |  | Nome di una persona. |
| `guarantor.contact.gender` | Valore: id o codice (`male`, `female`, `other`) |  | Sesso di una persona: id o codice. |
| `guarantor.contact.house_number` | string |  | Numero civico. |
| `guarantor.contact.id` | uuid |  | Id di un contatto esistente; da omettere per crearne uno. |
| `guarantor.contact.is_company` | boolean |  | True per un'azienda. |
| `guarantor.contact.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `guarantor.contact.last_name` | string |  | Cognome di una persona. |
| `guarantor.contact.name` | string |  | Nome di un'azienda, o nome completo di una persona. |
| `guarantor.contact.street` | string |  | Via. |
| `guarantor.contact.zip` | string |  | NPA. 4 cifre in Svizzera e nel Liechtenstein, altrove al massimo 10 lettere e cifre, senza contare spazi e trattini. |
| `guarantor.party` | object |  | Una parte esistente (id) o i dati di una nuova. |
| `guarantor.party.allow_duplicate` | boolean |  | Creare anche se esiste una comunione con gli stessi membri. |
| `guarantor.party.community_type` | Valore: id o codice (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Tipo di una nuova comunione: id o codice. |
| `guarantor.party.contact` | Valore: id o codice |  | Per il tipo persona o azienda: il contatto esistente. |
| `guarantor.party.date_start` | date o null |  | Per il tipo persona o azienda: il giorno dal quale è il proprio membro; null, anche il valore predefinito: nessuno lo sa, vale per ogni giorno. |
| `guarantor.party.id` | uuid |  | Id di una parte esistente; da omettere per crearne una. |
| `guarantor.party.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `guarantor.party.members` | Elenco di object |  | Membri di una nuova comunione. |
| `guarantor.party.name` | string |  | Nome; per una comunione composto dai membri se omesso. |
| `guarantor.party.type` | Valore: id o codice (`individual`, `company`, `community`) |  | Tipo di una nuova parte: id o codice. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `lease` | Valore: id o codice | sì | Contratto: il suo id. |
| `note` | string |  | Osservazione. |
