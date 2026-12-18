---
description: "atrion API property_create (POST /properties): Creates a property."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_create

`POST /api/atrion/v1/properties`

Creates a property. With dry_run it only checks and returns all errors.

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
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `buildings` | Elenco di object |  | Buildings of the new property, each like building.create without property; address fields left out come from the property. Without buildings, one with the address of the property is created. |
| `city` | string | sì | Place; for Switzerland the official locality of the postcode. |
| `country` | Valore: id o codice |  | Country: id or ISO code; default Switzerland. |
| `date_start` | date |  | Inizio dell'amministrazione; predefinito oggi. |
| `egrid` | string |  | Federal land register id of the plot (EGRID): CH and 12 digits; unique. |
| `house_number` | string |  | Numero civico. |
| `import_date` | date-time |  | Importato il |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `mandate` | Valore: id o codice | sì | Mandate the property belongs to: its id. Changes only in draft. |
| `market_value` | number |  | Market value in the currency of the mandate. |
| `name` | string |  | Name of the property; «street number» when left out. |
| `note` | string |  | Description (HTML). |
| `number` | string |  | Property number, unique in the whole instance, e.g. 12; proposed from the sequence when left out. No «/», which separates property and unit (12/101). |
| `street` | string | sì | Via. |
| `tax_value` | number |  | Tax value in the currency of the mandate. |
| `type` | Valore: id o codice (`residential`, `commercial`, `mixed`, `parking`, `land`) | sì | Kind of property: id or code of atrion.master.property.type. |
| `vat_option_end` | date |  | Opted for VAT until this day; empty while it lasts. |
| `vat_option_start` | date |  | Opted for VAT from this day (art. 22 VAT Act). |
| `zip` | string | sì | NPA. |
