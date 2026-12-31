---
description: "atrion API mandate_create (POST /mandates): Crea un mandato."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_create

`POST /api/atrion/v1/mandates`

Crea un mandato. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `mandate_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `mandate.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date |  | Fine della gestione. Indicata alla creazione, il mandato inizia come disdetto: resta attivo fino ad allora, e una data passata lo rende subito archiviabile. Richiede termination_reason; solo atrion Administrator. In seguito solo tramite mandate.terminate. |
| `date_start` | date |  | Inizio della gestione; predefinito oggi. Quando il mandato è attivo, cambia solo con un motivo. |
| `fiscal_year_end_month` | string: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12` |  | Mese il cui ultimo giorno chiude l'esercizio: da 1 a 12, come testo; predefinito 12. Quando il mandato è attivo, cambia solo con un motivo. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Lingua di corrispondenza. |
| `legal_owner` | object |  | A chi appartiene l'immobile, sempre una parte: esattamente uno tra party (una persona, azienda o comunione) e contact, che rappresenta la propria parte persona o azienda (trovata o creata). Una modifica successiva è registrata nello storico. |
| `legal_owner.contact` | object |  | Un contatto esistente (id) o i dati di uno nuovo. |
| `legal_owner.contact.allow_duplicate` | boolean |  | Creare anche se esiste un contatto con lo stesso nome. |
| `legal_owner.contact.city` | string |  | Località. |
| `legal_owner.contact.first_name` | string |  | Nome di una persona. |
| `legal_owner.contact.gender` | Valore: id o codice (`male`, `female`, `other`) |  | Sesso di una persona: id o codice. |
| `legal_owner.contact.house_number` | string |  | Numero civico. |
| `legal_owner.contact.id` | uuid |  | Id di un contatto esistente; da omettere per crearne uno. |
| `legal_owner.contact.is_company` | boolean |  | True per un'azienda. |
| `legal_owner.contact.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `legal_owner.contact.last_name` | string |  | Cognome di una persona. |
| `legal_owner.contact.name` | string |  | Nome di un'azienda, o nome completo di una persona. |
| `legal_owner.contact.street` | string |  | Via. |
| `legal_owner.contact.zip` | string |  | NPA. 4 cifre in Svizzera e nel Liechtenstein, altrove al massimo 10 lettere e cifre, senza contare spazi e trattini. |
| `legal_owner.party` | object |  | Una parte esistente (id) o i dati di una nuova. |
| `legal_owner.party.allow_duplicate` | boolean |  | Creare anche se esiste una comunione con gli stessi membri. |
| `legal_owner.party.community_type` | Valore: id o codice (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Tipo di una nuova comunione: id o codice. |
| `legal_owner.party.contact` | Valore: id o codice |  | Per il tipo persona o azienda: il contatto esistente. |
| `legal_owner.party.date_start` | date o null |  | Per il tipo persona o azienda: il giorno dal quale è il proprio membro; null, anche il valore predefinito: nessuno lo sa, vale per ogni giorno. |
| `legal_owner.party.id` | uuid |  | Id di una parte esistente; da omettere per crearne una. |
| `legal_owner.party.lang` | string |  | Lingua di corrispondenza, p. es. de_CH. |
| `legal_owner.party.members` | Elenco di object |  | Membri di una nuova comunione. |
| `legal_owner.party.name` | string |  | Nome; per una comunione composto dai membri se omesso. |
| `legal_owner.party.type` | Valore: id o codice (`individual`, `company`, `community`) |  | Tipo di una nuova parte: id o codice. |
| `management_scope` | Valore: id o codice (`full`, `administrative`, `technical`) |  | Tipo di amministrazione: id o codice di atrion.master.management.scope; predefinito full. |
| `management_unit` | Valore: id o codice |  | Amministrazione: id o codice di atrion.management.unit. Obbligatoria se ne è attiva più di una; predefinita: l'unica attiva. |
| `number` | string |  | Numero del mandato, p. es. 1001; proposto dalla sequenza se omesso. Cambia solo in bozza. |
| `retention_years` | integer |  | Anni per cui i suoi documenti si conservano almeno dopo la fine; 10 o più, predefinito 10. |
| `teams` | Elenco di Valore: id o codice |  | Team che seguono il mandato, oltre a quelli della sua amministrazione; i loro membri lo vedono. L'elenco completo degli id; uno alla volta: team.attach e team.detach. |
| `termination_reason` | Valore: id o codice (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) |  | Perché il mandato termina: id o codice di atrion.master.termination.reason; alla creazione solo insieme a date_end. |
| `type` | Valore: id o codice (`rental`, `condominium`, `cooperative`) | sì | Tipo di mandato: id o codice di atrion.master.mandate.type; modificabile solo in bozza. |
| `vat_liable` | boolean |  | La contabilità del mandato è iscritta nel registro IVA (con vat_number). |
| `vat_liable_start` | date |  | Assoggettato all'IVA da questo giorno; richiede vat_liable. |
| `vat_number` | string |  | Numero IVA della società del mandato. |
| `vat_option` | boolean |  | Valore predefinito dei nuovi immobili: opzione per l'IVA dall'inizio della loro amministrazione. |
| `vat_period` | string: `month`, `quarter`, `half_year`, `year` |  | Con quale frequenza è dovuto il rendiconto IVA: month, quarter (predefinito), half_year o year. |
