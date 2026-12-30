---
description: "atrion API lease_update (PATCH /leases/{id}): Modifica campi del contratto di locazione."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_update

`PATCH /api/atrion/v1/leases/{id}`

Modifica campi del contratto di locazione. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_update` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `agreements` | string |  | Accordi particolari (HTML). |
| `correspondence_contact` | Valore: id o codice |  | Con correspondence_to contact: id del contatto. Vale per il conduttore per cui è stato indicato. |
| `correspondence_to` | string: `party`, `unit`, `contact` |  | Dove vanno le lettere: party (indirizzo del conduttore, predefinito), unit (indirizzo dell'immobile, dall'inizio alla fine del contratto; prima e dopo l'indirizzo del conduttore) o contact. |
| `date_fixed_end` | date |  | A tempo determinato fino al; null: a tempo indeterminato. |
| `date_signed` | date |  | Quando è stato firmato il contratto. |
| `date_start` | date |  | Primo giorno del contratto. |
| `family_home` | boolean |  | Abitazione di una famiglia: una disdetta richiede il consenso di entrambi i coniugi o partner. |
| `furnished_room` | boolean |  | Una camera ammobiliata locata da sola: bastano due settimane di preavviso (art. 266e CO). |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `index_clause` | boolean |  | Contratto indicizzato: la pigione segue l'indice dei prezzi al consumo (art. 269b CO). L'indice su cui si basa è nella pigione (index_month, index_base_month, index_value). False toglie la clausola con le sue condizioni. |
| `index_clause_below` | boolean |  | Se la pigione può scendere sotto la prima. |
| `index_clause_flat_rates` | boolean |  | Se anche i forfait delle spese accessorie seguono l'indice. |
| `index_clause_interval` | integer |  | Numero minimo di mesi tra due adeguamenti; 0: nulla di concordato. |
| `index_clause_max_rent` | number |  | Pigione netta massima al mese in CHF; 0: nulla di concordato. |
| `index_clause_month` | integer |  | Mese dell'anno in cui la pigione viene adeguata, da 1 a 12; 0: qualsiasi mese. |
| `index_clause_notice` | integer |  | Con quanto anticipo si comunica un adeguamento, in index_clause_notice_unit; 0: niente di concordato. |
| `index_clause_notice_unit` | string: `days`, `months` |  | Unità di index_clause_notice: giorni o mesi; se omessa, mesi. |
| `index_clause_share` | number |  | Quota del rincaro trasferita in per cento, al massimo 100; 100 per una nuova clausola se omessa. |
| `index_clause_threshold` | number |  | Punti di cui l'indice deve cambiare prima che la pigione venga adeguata; 0: nulla di concordato. |
| `initial_form_first_letting` | boolean |  | L'oggetto non è mai stato locato: non c'è una pigione precedente. |
| `initial_form_improvements` | boolean |  | La pigione aumenta per migliorie che accrescono il valore. |
| `initial_form_increase_reason` | string |  | Obbligatorio se la pigione iniziale è superiore alla precedente, e per una prima locazione. Nella lingua del modulo. |
| `initial_form_previous_advance` | number |  | Acconto precedente delle spese accessorie in CHF al mese. Usato solo finché atrion non ha una pigione di un contratto precedente. |
| `initial_form_previous_cost_level` | date |  | Giorno fino al quale gli aumenti dei costi sono compresi nella pigione precedente. Usato solo finché atrion non ha una pigione di un contratto precedente. |
| `initial_form_previous_flat` | number |  | Spese accessorie forfettarie precedenti in CHF al mese. Usato solo finché atrion non ha una pigione di un contratto precedente. |
| `initial_form_previous_index` | Valore: id o codice |  | Indice dei prezzi al consumo della pigione precedente: id di price_index. Usato solo finché atrion non ha una pigione di un contratto precedente. |
| `initial_form_previous_net` | number |  | Pigione netta precedente in CHF al mese; 0: non nota. Usato solo finché atrion non ha una pigione di un contratto precedente. |
| `initial_form_previous_rate` | number |  | Tasso di riferimento della pigione precedente in percento; 0: non noto. Usato solo finché atrion non ha una pigione di un contratto precedente. |
| `initial_form_previous_since` | date |  | Primo giorno della pigione precedente. Usato solo finché atrion non ha una pigione di un contratto precedente. |
| `initial_form_previous_until` | date |  | Ultimo giorno della pigione precedente; predefinito il giorno prima del contratto. Usato solo finché atrion non ha una pigione di un contratto precedente. |
| `initial_form_reservations` | string |  | Per aumenti successivi, dal contratto precedente o dall'ultimo adeguamento. |
| `initial_form_subsidies` | string: `no`, `yes` |  | Solo se la pigione aumenta per migliorie che accrescono il valore: se sono stati ricevuti contributi pubblici. |
| `invoice_contact` | Valore: id o codice |  | Con invoice_to contact: id del contatto. |
| `invoice_to` | string: `party`, `unit`, `contact` |  | Dove vanno le fatture: party (indirizzo di fatturazione del conduttore, altrimenti dove vanno le lettere, predefinito), unit o contact. |
| `joint_liability` | boolean |  | Se i membri di una comunione (coppia, appartamento condiviso) rispondono ciascuno dell'intera pigione; predefinito true. |
| `main_lease` | Valore: id o codice |  | Il contratto a cui questo appartiene, per es. quello dell'appartamento per un posteggio: il suo id. Stesso mandato e stesso conduttore; se omesso, il conduttore viene ripreso da esso. |
| `min_end_landlord` | date |  | Durata minima: il primo giorno in cui il locatore può terminare il contratto. |
| `min_end_tenant` | date |  | Durata minima: il primo giorno in cui il conduttore può terminare il contratto. |
| `note` | string |  | Nota interna. |
| `notice_dates` | Elenco di string |  | Giorni dell'anno per i quali il contratto può essere disdetto, MM-GG, per es. 03-31; null: ogni fine mese. |
| `notice_months` | integer |  | Termine di disdetta in mesi; proposto dal tipo di contratto. |
| `notice_weeks` | integer |  | Termine di disdetta in settimane anziché in mesi. |
| `option_count` | integer |  | Quante volte può essere esercitata; 0: non indicato. |
| `option_date` | date |  | Il giorno dal quale l'opzione prolunga il contratto. |
| `option_kind` | string: `real`, `not_real` |  | Opzione del conduttore di prolungare il contratto: real (alle condizioni note) o not_real (le condizioni si concordano allora); null: nessuna, il che toglie le sue condizioni. |
| `option_months` | integer |  | Mesi di cui l'opzione prolunga il contratto, ogni volta; 0: non indicato. |
| `option_until` | date |  | Ultimo giorno in cui il conduttore può esercitare l'opzione. |
| `persons` | integer |  | Numero di persone. |
| `previous_tenant_number` | string |  | Numero del conduttore nel sistema precedente, solo per la ricerca. |
| `purpose` | string |  | Scopo d'uso. |
| `reason` | string |  | Perché cambiano i dati di base. Obbligatorio quando il record non è più una bozza e cambia uno di questi campi: date_start, joint_liability, type, unit, vat_option_end, vat_option_start. Conservato solo se uno di essi cambia. |
| `separately_terminable` | boolean |  | Se un contratto collegato può terminare senza il suo contratto principale. |
| `tenant` | object |  | Il conduttore: esattamente uno tra party (una esistente per id o i dati di una nuova persona, azienda o comunione) e contact, che rappresenta la propria parte di persona o azienda (trovata o creata). Può mancare in bozza; dopo l'attivazione il conduttore cambia con lease.change_tenant. |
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
| `type` | Valore: id o codice (`residential`, `commercial`, `parking`, `ancillary`, `agricultural`) |  | Tipo di contratto: id o codice di atrion.master.lease.type; se omesso, proposto secondo tipo e utilizzo dell'oggetto. |
| `unit` | Valore: id o codice |  | L'unico oggetto locato: il suo id. Un appartamento e il suo posteggio sono due contratti. |
| `vat_option_end` | date |  | Opzione per l'IVA fino a questo giorno; vuoto finché dura. Termina in ogni caso con il contratto e con l'opzione dell'immobile. |
| `vat_option_start` | date |  | Opzione per l'IVA da questo giorno (art. 22 LIVA); null: nessuna opzione. Se omesso in un nuovo contratto: il suo inizio, se l'immobile è optato in quel giorno. Solo finché l'immobile è optato; mai per un contratto d'abitazione o ciò che ne fa parte. |
