---
description: "atrion API unit_ownership_end (POST /unit_ownerships/{id}/end): Cambia il proprietario di un oggetto in proprietà per piani: termina la proprietà in un …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_end

`POST /api/atrion/v1/unit_ownerships/{id}/end`

Cambia il proprietario di un oggetto in proprietà per piani: termina la proprietà in un giorno con un motivo, eventualmente con il successore dal giorno seguente. Resta nello storico; i membri della comunione dei comproprietari per piani seguono.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `unit_ownership_end` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `unit_ownership.end` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date | sì | Ultimo giorno della proprietà. |
| `end_reason` | Valore: id o codice (`sale`, `death`, `divorce`, `left`, `other`) | sì | Perché termina: id o codice, p. es. vendita o decesso. |
| `successor` | object |  | Acquirente o eredi, proprietari dal giorno dopo date_end, nello stesso passo. |
| `successor.owner` | object | sì | Chi è proprietario dal giorno seguente, indicato come per unit_ownership.create. |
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
| `successor.owner.contact.zip` | string |  | NPA. 4 cifre in Svizzera e nel Liechtenstein, altrove al massimo 10 lettere e cifre, senza contare spazi e trattini. |
| `successor.owner.party` | object |  | Una parte esistente (id) o i dati di una nuova. |
| `successor.owner.party.allow_duplicate` | boolean |  | Creare anche se esiste una comunione con gli stessi membri. |
| `successor.owner.party.community_type` | Valore: id o codice (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Tipo di una nuova comunione: id o codice. |
| `successor.owner.party.contact` | Valore: id o codice |  | Per il tipo persona o azienda: il contatto esistente. |
| `successor.owner.party.date_start` | date o null |  | Per il tipo persona o azienda: il giorno dal quale è il proprio membro; null, anche il valore predefinito: nessuno lo sa, vale per ogni giorno. |
| `successor.owner.party.id` | uuid |  | Id di una parte esistente; da omettere per crearne una. |
| `successor.owner.party.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `successor.owner.party.members` | Elenco di object |  | Membri di una nuova comunione. |
| `successor.owner.party.name` | string |  | Nome; per una comunione composto dai membri se omesso. |
| `successor.owner.party.type` | Valore: id o codice (`individual`, `company`, `community`) |  | Tipo di una nuova parte: id o codice. |
| `successor.owner_occupied` | boolean |  | Il nuovo proprietario abita nell'oggetto. |
| `successor.share` | object o null |  | Quota come frazione; predefinita la quota terminata. |
