---
description: "atrion API property_update (PATCH /properties/{id}): Modifica campi dell'immobile."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_update

`PATCH /api/atrion/v1/properties/{id}`

Modifica campi dell'immobile. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `property_update` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `property.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `city` | string |  | Località; per la Svizzera la località ufficiale del NPA. |
| `country` | Valore: id o codice |  | Paese: id o codice ISO; per default la Svizzera. |
| `date_start` | date |  | Inizio della gestione; predefinito oggi. |
| `egrid` | string |  | Identificatore federale del fondo (EGRID): CH e 12 cifre; univoco. |
| `house_number` | string |  | Numero civico. |
| `house_number_suffix` | string |  | Complemento del numero civico, p. es. a in 12a. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `lease_notice_dates` | Elenco di string |  | Scadenze di disdetta usuali del luogo nel formato MM-GG, per es. 03-31 e 09-30; proposte per i nuovi contratti al posto di quelle del tipo di contratto; null se non ce ne sono. |
| `mandate` | Valore: id o codice |  | Mandato a cui appartiene l'immobile: il suo id. Cambia solo in bozza. |
| `market_value` | number |  | Valore venale nella valuta del mandato. |
| `mortgages` | Elenco di object |  | Ipoteche da aggiungere o modificare: con id modificata, senza id aggiunta; nessuna viene rimossa, un'ipoteca rimborsata riceve date_end. |
| `name` | string |  | Nome dell'immobile; se omesso, «via numero». |
| `note` | string |  | Descrizione (HTML). |
| `number` | string |  | Numero dell'immobile, univoco nell'intera istanza, p. es. 12; se omesso, proposto dalla sequenza. Nessuna «/», che separa immobile e oggetto (12/101). |
| `ownership_form` | Valore: id o codice (`sole`, `co`, `joint`, `condominium`, `building_right`) |  | Forma di proprietà secondo il CC: id o codice di atrion.master.ownership.form (sole, co, joint, condominium, building_right). Se omessa, atrion la propone in base ai proprietari attuali e al tipo di mandato; null la fa proporre di nuovo. |
| `reason` | string |  | Perché cambiano i dati di base. Obbligatorio quando il record non è più una bozza e cambia uno di questi campi: city, country, date_start, egrid, house_number, house_number_suffix, mandate, name, number, street, type, vat_option_art22, vat_option_end, vat_option_full, vat_option_start, zip. Conservato solo se uno di essi cambia. |
| `street` | string |  | Via. |
| `tax_value` | number |  | Valore fiscale nella valuta del mandato. |
| `type` | Valore: id o codice (`residential`, `commercial`, `mixed`, `parking`, `land`) |  | Tipo di immobile: id o codice di atrion.master.property.type. |
| `vat_option_art22` | boolean |  | Opzione vera e propria secondo l'art. 22 LIVA («echt optiert» in Rimo R5); richiede vat_option_start. |
| `vat_option_end` | date |  | Opzione per l'IVA fino a questo giorno; vuoto finché dura. |
| `vat_option_full` | boolean |  | L'opzione copre l'intero immobile: quota d'imposta precedente 100 %; richiede vat_option_start. |
| `vat_option_start` | date |  | Opzione per l'IVA da questo giorno (art. 22 LIVA). |
| `zip` | string |  | NPA. 4 cifre in Svizzera e nel Liechtenstein, altrove al massimo 10 lettere e cifre, senza contare spazi e trattini. |
