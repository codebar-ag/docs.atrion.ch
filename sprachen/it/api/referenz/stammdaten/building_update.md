---
description: "atrion API building_update (PATCH /buildings/{id}): Modifica campi dell'edificio."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_update

`PATCH /api/atrion/v1/buildings/{id}`

Modifica campi dell'edificio. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `building_update` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `building.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `city` | string |  | Località; se omessa, quella dell'immobile, per la Svizzera la località ufficiale. |
| `country` | Valore: id o codice |  | Paese: id o codice ISO; se omesso, quello dell'immobile. |
| `egid` | integer |  | Identificatore federale dell'edificio (REA), da 1 a 999 999 999; univoco. |
| `floors_above` | integer |  | Piani fuori terra. |
| `floors_below` | integer |  | Piani interrati. |
| `group` | string |  | Complesso o blocco a cui appartiene l'edificio. |
| `house_number` | string |  | Numero civico; se omesso, quello dell'immobile. |
| `insurance_value` | number |  | Valore d'assicurazione dell'edificio nella valuta del mandato. |
| `insurance_value_date` | date |  | Giorno dal quale vale il valore d'assicurazione. |
| `name` | string |  | Nome dell'edificio; se omesso, «via numero». |
| `property` | Valore: id o codice |  | Immobile a cui appartiene l'edificio: il suo id. Cambia solo finché l'immobile è in bozza. |
| `street` | string |  | Via; se omessa, quella dell'immobile. |
| `volume_m3` | number |  | Volume in m³ (SIA 416). |
| `year_built` | integer |  | Anno di costruzione. |
| `year_renovated` | integer |  | Anno dell'ultima ristrutturazione. |
| `zip` | string |  | NPA; se omesso, quello dell'immobile. |
