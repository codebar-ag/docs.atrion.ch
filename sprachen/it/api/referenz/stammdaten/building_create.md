---
description: "atrion API building_create (POST /buildings): Creates a building."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_create

`POST /api/atrion/v1/buildings`

Creates a building. With dry_run it only checks and returns all errors.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `building_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `building.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `city` | string |  | Place; from the property when left out, for Switzerland the official locality. |
| `country` | Valore: id o codice |  | Country: id or ISO code; from the property when left out. |
| `egid` | integer |  | Federal building id (GWR), 1 to 999 999 999; unique. |
| `floors_above` | integer |  | Floors above ground. |
| `floors_below` | integer |  | Floors below ground. |
| `group` | string |  | Estate or block the building belongs to. |
| `house_number` | string |  | House number; from the property when left out. |
| `import_date` | date-time |  | Importato il |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `insurance_value` | number |  | Building insurance value in the currency of the mandate. |
| `insurance_value_date` | date |  | Day the insurance value applies from. |
| `name` | string |  | Name of the building; «street number» when left out. |
| `property` | Valore: id o codice | sì | Property the building belongs to: its id. Moves only while the property is in draft. |
| `street` | string |  | Street; from the property when left out. |
| `volume_m3` | number |  | Volume in m³ (SIA 416). |
| `year_built` | integer |  | Year built. |
| `year_renovated` | integer |  | Year of the last renovation. |
| `zip` | string |  | Postcode; from the property when left out. |
