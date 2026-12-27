---
description: "atrion API property_create (POST /properties): Crea un immobile."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_create

`POST /api/atrion/v1/properties`

Crea un immobile. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `property_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `property.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `buildings` | Elenco di object |  | Edifici del nuovo immobile, ciascuno come building.create senza property; i campi d'indirizzo omessi vengono dall'immobile. Senza edifici, ne viene creato uno con l'indirizzo dell'immobile. |
| `mortgages` | Elenco di object |  | Ipoteche da aggiungere o modificare: con id modificata, senza id aggiunta; nessuna viene rimossa, un'ipoteca rimborsata riceve date_end. |
| `mandate` | Valore: id o codice | sì | Mandato a cui appartiene l'immobile: il suo id. Cambia solo in bozza. |
| `number` | string |  | Numero dell'immobile, univoco nell'intera istanza, p. es. 12; se omesso, proposto dalla sequenza. Nessuna «/», che separa immobile e oggetto (12/101). |
| `name` | string |  | Nome dell'immobile; se omesso, «via numero». |
| `street` | string | sì | Via. |
| `house_number` | string |  | Numero civico. |
| `house_number_suffix` | string |  | Complemento del numero civico, p. es. a in 12a. |
| `zip` | string | sì | NPA. |
| `city` | string | sì | Località; per la Svizzera la località ufficiale del NPA. |
| `country` | Valore: id o codice |  | Paese: id o codice ISO; per default la Svizzera. |
| `type` | Valore: id o codice (`residential`, `commercial`, `mixed`, `parking`, `land`) | sì | Tipo di immobile: id o codice di atrion.master.property.type. |
| `ownership_form` | Valore: id o codice (`sole`, `co`, `joint`, `condominium`, `building_right`) |  | Forma di proprietà secondo il CC: id o codice di atrion.master.ownership.form (sole, co, joint, condominium, building_right). Se omessa, atrion la propone in base ai proprietari attuali e al tipo di mandato; null la fa proporre di nuovo. |
| `egrid` | string |  | Identificatore federale del fondo (EGRID): CH e 12 cifre; univoco. |
| `date_start` | date |  | Inizio dell'amministrazione; predefinito oggi. |
| `vat_option_start` | date |  | Opzione per l'IVA da questo giorno (art. 22 LIVA). |
| `vat_option_end` | date |  | Opzione per l'IVA fino a questo giorno; vuoto finché dura. |
| `vat_option_art22` | boolean |  | Opzione vera e propria secondo l'art. 22 LIVA («echt optiert» in Rimo R5); richiede vat_option_start. |
| `vat_option_full` | boolean |  | L'opzione copre l'intero immobile: quota d'imposta precedente 100 %; richiede vat_option_start. |
| `market_value` | number |  | Valore venale nella valuta del mandato. |
| `tax_value` | number |  | Valore fiscale nella valuta del mandato. |
| `note` | string |  | Descrizione (HTML). |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `lease_notice_dates` | string |  | Scadenze di disdetta usuali del luogo, per es. 31.3., 30.9.; proposte per i nuovi contratti al posto di quelle del tipo di contratto. |
