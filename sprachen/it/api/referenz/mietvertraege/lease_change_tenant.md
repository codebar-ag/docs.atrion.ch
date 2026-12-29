---
description: "atrion API lease_change_tenant (POST /leases/{id}/change_tenant): Il contratto attivo passa a un altro conduttore da un certo giorno, per es. da una coppia …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_change_tenant

`POST /api/atrion/v1/leases/{id}/change_tenant`

Il contratto attivo passa a un altro conduttore da un certo giorno, per es. da una coppia a una delle due persone dopo una separazione. Il contratto resta lo stesso. Chi entra in una comunione o la lascia modifica le appartenenze della parte (membership.create, membership.end), non il contratto.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_change_tenant` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease.change_tenant` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date | sì | Primo giorno del nuovo conduttore; il precedente resta fino al giorno prima. |
| `linked_leases` | Elenco di uuid |  | Contratti collegati che passano anch'essi al nuovo conduttore: i loro id; predefinito tutti quelli in corso. Un contratto omesso mantiene il suo conduttore e non è più collegato. |
| `reason` | string | sì | Perché cambia il conduttore, per es. separazione. |
| `tenant` | object | sì | Il nuovo conduttore: esattamente uno tra party (una esistente per id o i dati di una nuova) e contact. |
| `tenant.contact` | object |  | Un contatto esistente (id) o i dati di uno nuovo. |
| `tenant.contact.allow_duplicate` | boolean |  | Creare anche se esiste un contatto con lo stesso nome. |
| `tenant.contact.city` | string |  | Località. |
| `tenant.contact.first_name` | string |  | Nome di una persona. |
| `tenant.contact.gender` | Valore: id o codice (`male`, `female`, `other`) |  | Sesso di una persona: id o codice. |
| `tenant.contact.house_number` | string |  | Numero civico. |
| `tenant.contact.id` | uuid |  | Id di un contatto esistente; da omettere per crearne uno. |
| `tenant.contact.is_company` | boolean |  | True per un'azienda. |
| `tenant.contact.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `tenant.contact.last_name` | string |  | Cognome di una persona. |
| `tenant.contact.name` | string |  | Nome di un'azienda, o nome completo di una persona. |
| `tenant.contact.street` | string |  | Via. |
| `tenant.contact.zip` | string |  | NPA. 4 cifre in Svizzera e nel Liechtenstein, altrove al massimo 10 lettere e cifre, senza contare spazi e trattini. |
| `tenant.party` | object |  | Una parte esistente (id) o i dati di una nuova. |
| `tenant.party.allow_duplicate` | boolean |  | Creare anche se esiste una comunione con gli stessi membri. |
| `tenant.party.community_type` | Valore: id o codice (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Tipo di una nuova comunione: id o codice. |
| `tenant.party.contact` | Valore: id o codice |  | Per il tipo persona o azienda: il contatto esistente. |
| `tenant.party.date_start` | date o null |  | Per il tipo persona o azienda: il giorno dal quale è il proprio membro; null, anche il valore predefinito: nessuno lo sa, vale per ogni giorno. |
| `tenant.party.id` | uuid |  | Id di una parte esistente; da omettere per crearne una. |
| `tenant.party.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `tenant.party.members` | Elenco di object |  | Membri di una nuova comunione. |
| `tenant.party.name` | string |  | Nome; per una comunione composto dai membri se omesso. |
| `tenant.party.type` | Valore: id o codice (`individual`, `company`, `community`) |  | Tipo di una nuova parte: id o codice. |
