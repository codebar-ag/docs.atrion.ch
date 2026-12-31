---
description: "atrion API unit_create (POST /units): Crea un oggetto."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_create

`POST /api/atrion/v1/units`

Crea un oggetto. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `unit_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `unit.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `admin_number` | string |  | Numero amministrativo dell'abitazione (REA). |
| `ancillary_rooms` | Elenco di object |  | L'elenco completo dei locali accessori; sostituisce quelli esistenti. |
| `area_m2` | number |  | Superficie locabile in m². |
| `building` | Valore: id o codice |  | Edificio dell'oggetto: il suo id. Obbligatorio tranne per i tipi di oggetto all'aperto; se l'immobile ha esattamente un edificio, viene preso quello. |
| `equipment` | Elenco di Valore: id o codice (`dishwasher`, `washing_tower`, `balcony`, `terrace`, `garden_seating`, `lift`, `parquet`, `underfloor_heating`, `fireplace`, `wheelchair`) |  | Dotazione, l'elenco completo: id o codici di atrion.master.equipment, per es. dishwasher. Filtro: = oggetti che lo hanno (più condizioni: tutte), in: almeno uno di essi. |
| `ewid` | integer |  | Identificatore federale dell'abitazione (REA), da 1 a 999, univoco nell'edificio; solo per tipi di oggetto con EWID. |
| `external_numbers` | Elenco di object |  | Numeri da aggiungere o modificare: con id modificato, senza id aggiunto. Un nuovo numero termina il giorno prima il numero aperto dello stesso tipo; nessuno viene rimosso. |
| `fit_out_standard` | Valore: id o codice (`simple`, `average`, `upscale`, `luxury`) |  | Standard di finitura: id o codice di atrion.master.fit.out.standard, per es. upscale. |
| `floor` | Valore: id o codice (`ug3`, `ug2`, `ug1`, `eg`, `og1`, `og2`, `og3`, `og4`, `og5`, `og6`, `og7`, `og8`, `og9`, `og10`, `og11`, `og12`, `og13`, `og14`, `og15`, `og16`, `og17`, `og18`, `og19`, `og20`, `og21`, `og22`, `og23`, `og24`, `og25`, `og26`, `og27`, `og28`, `og29`, `og30`, `dg`, `ag`) |  | Piano: id o codice di atrion.master.floor, p. es. og2. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `key_overrides` | Elenco di object |  | Sovrascritture da aggiungere o modificare: con id modificata, senza id aggiunta. Una nuova sovrascrittura termina il giorno prima quella aperta della stessa chiave; nessuna viene rimossa. |
| `lease_name` | string |  | Nome nel contratto di locazione; per default il nome. |
| `lease_note` | string |  | Cos'altro indica il contratto di locazione. |
| `name` | string |  | Nome; se omesso, proposto da tipo, locali, piano e posizione. |
| `note` | string |  | Osservazione interna; mai nel contratto né in una lettera. |
| `number` | string |  | Numero dell'oggetto, univoco nell'immobile, p. es. 101; se omesso, il prossimo numero libero. |
| `oto_id` | string |  | Id della presa in fibra ottica (OTO): il numero esterno aperto del tipo fibre_oto; impostarlo aggiunge o modifica quel numero. |
| `physical_number` | string |  | Numero fisico dell'abitazione (REA). |
| `position` | string |  | Posizione sul piano, p. es. sinistra. |
| `property` | Valore: id o codice | sì | Immobile a cui appartiene l'oggetto: il suo id. Resta con l'oggetto. |
| `room_height` | number |  | Altezza del locale in m. |
| `rooms` | number |  | Locali a passi di 0.5, p. es. 3.5. |
| `shared_use` | Elenco di Valore: id o codice (`laundry`, `drying`, `bicycle`, `garden`, `hobby`, `roof_terrace`) |  | Locali e superfici condivisi con altri, l'elenco completo: id o codici di atrion.master.shared.facility, p. es. laundry. |
| `target_rent` | Elenco di object |  | A quanto l'oggetto va locato, dal suo primo giorno: l'elenco completo delle componenti con una pigione netta superiore a 0. Obbligatorio, salvo nella proprietà per piani e per uso proprio (vacancy_reason own_use). Modifiche successive: target_rent.create. |
| `target_rent_start` | date |  | Primo giorno di target_rent; predefinito il primo giorno dell'oggetto. Per un oggetto più vecchio di quanto si sa della sua pigione; al più tardi oggi. |
| `type` | Valore: id o codice (`apartment`, `house`, `studio`, `office`, `retail`, `commercial`, `storage`, `hobby`, `ancillary`, `garage_space`, `garage`, `outdoor_parking`, `motorbike`, `other`) | sì | Tipo di oggetto: id o codice di atrion.master.unit.type. |
| `usage` | Valore: id o codice (`residential`, `commercial`, `mixed`) |  | Uso: id o codice di atrion.master.unit.usage; per default dal tipo di oggetto. |
| `vacancy_reason` | Valore: id o codice (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) |  | Motivo dello sfitto odierno; alla creazione il motivo del primo sfitto: id o codice di atrion.master.vacancy.reason, per default vacant (first_letting per un nuovo edificio). |
| `value_quota` | number |  | Quota di valore in per mille (proprietà per piani). |
