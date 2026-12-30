---
description: "atrion API lease_capture (POST /op/lease.capture): Registra un contratto in una volta: un contratto per oggetto, collegato al primo, con la prima pigione, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_capture

`POST /api/atrion/v1/op/lease.capture`

Registra un contratto in una volta: un contratto per oggetto, collegato al primo, con la prima pigione, l'opzione IVA e le fideiussioni, il conduttore e la garanzia locativa. Si salva tutto o niente; con dry_run verifica soltanto e restituisce tutti gli errori con la loro posizione, per es. leases[1].date_start. Un oggetto locato all'inizio viene rifiutato, con l'indicazione del contratto in corso. Con gli id di contratti in bozza li continua: i campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_capture` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease.capture` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `activate` | boolean |  | Attivare subito i contratti; false: restano in bozza. |
| `deposit` | object |  | La garanzia locativa, con i campi di lease_deposit.create; una nuova richiede type e amount_agreed. Si trova sul primo contratto; se questo ne ha già una non liberata, viene modificata e ciò che è omesso resta invariato. |
| `deposit.account_number` | string |  | IBAN o numero di conto; un IBAN viene verificato. |
| `deposit.amount_agreed` | number |  | Importo concordato in CHF, maggiore di 0. Per un'abitazione tutte le garanzie non ancora liberate sono insieme al massimo tre pigioni lorde dei contratti coperti (art. 257e cpv. 2 CO); di più viene rifiutato senza over_limit_reason. Le quote sociali non contano. |
| `deposit.amount_paid` | number |  | Importo versato finora in CHF, al massimo quello concordato. Registrare un nuovo pagamento con lease_deposit.pay. |
| `deposit.covers_linked` | boolean |  | Se copre anche gli altri contratti indicati qui; predefinito true per una nuova garanzia. |
| `deposit.date_paid` | date |  | Giorno dell'ultimo pagamento o della garanzia; null se amount_paid è stato versato in un giorno che nessuno conosce, p. es. per una garanzia ripresa. Registrare un nuovo pagamento con lease_deposit.pay. |
| `deposit.import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `deposit.import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `deposit.import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `deposit.institution` | Valore: id o codice |  | Banca o assicurazione, una parte: il suo id. |
| `deposit.note` | string |  | Nota interna. |
| `deposit.over_limit_reason` | string |  | Perché la garanzia di un'abitazione supera il massimo, ad es. per un accordo precedente o ripresa con l'immobile. Con il motivo una tale garanzia si salva; ogni garanzia aggiunta o modificata oltre il massimo richiede il proprio. Mai per un nuovo accordo. |
| `deposit.policy_number` | string |  | Numero della polizza o della garanzia. |
| `deposit.reason` | string |  | Perché cambiano i dati di base. Obbligatorio quando il record non è più una bozza e cambia uno di questi campi: amount_agreed, amount_paid, date_paid, type. Conservato solo se uno di essi cambia. |
| `deposit.type` | string: `cash`, `account`, `guarantee`, `insurance`, `share` |  | Tipo: cash (contanti), account (conto di garanzia), guarantee (garanzia bancaria), insurance (assicurazione di garanzia) o share (quota sociale di una cooperativa d'abitazione: capitale della cooperativa, non una garanzia). Il denaro o le cartevalori vanno depositati presso una banca a nome del conduttore (art. 257e cpv. 1 CO), anche una garanzia in contanti. |
| `leases` | Elenco di object | sì | I contratti, uno per oggetto: prima il contratto principale, per es. dell'appartamento, poi quelli che ne fanno parte, per es. del posteggio. |
| `tenant` | object |  | L'unico conduttore di tutti questi contratti: esattamente uno tra party, contact e contacts. Può mancare finché sono in bozza. |
| `tenant.community_type` | Valore: id o codice (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Tipo di comunione di più contatti: id o codice, per es. couple, cohabitation o flatshare. |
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
| `tenant.contacts` | Elenco di object |  | Le persone che locano insieme, esistenti o nuove. Una vale per sé; due o più diventano una comunione del tipo community_type, o quella che già formano. |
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
