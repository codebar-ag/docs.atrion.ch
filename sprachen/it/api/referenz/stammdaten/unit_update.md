---
description: "atrion API unit_update (PATCH /units/{id}): Changes fields of a unit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_update

`PATCH /api/atrion/v1/units/{id}`

Changes fields of a unit. Fields left out stay as they are.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `unit_update` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `unit.update` versione 1 |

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
| `admin_number` | string |  | Administrative dwelling number (GWR). |
| `ancillary_rooms` | string |  | Ancillary rooms, e.g. cellar 12. |
| `area_m2` | number |  | Lettable area in m². |
| `building` | Valore: id o codice |  | Building of the unit: its id. Required except for outdoor unit types; when the property has exactly one building, it is taken. |
| `ewid` | integer |  | Federal dwelling id (GWR), 1 to 999, unique in the building; only for unit types with EWID. |
| `floor` | Valore: id o codice (`ug3`, `ug2`, `ug1`, `eg`, `og1`, `og2`, `og3`, `og4`, `og5`, `og6`, `og7`, `og8`, `og9`, `og10`, `og11`, `og12`, `og13`, `og14`, `og15`, `og16`, `og17`, `og18`, `og19`, `og20`, `og21`, `og22`, `og23`, `og24`, `og25`, `og26`, `og27`, `og28`, `og29`, `og30`, `dg`, `ag`) |  | Floor: id or code of atrion.master.floor, e.g. og2. |
| `lease_name` | string |  | Name in the lease; default the name. |
| `name` | string |  | Name; proposed from type, rooms, floor and position when left out. |
| `number` | string |  | Unit number, unique in the property, e.g. 101; the next free number when left out. |
| `oto_id` | string |  | Id of the fibre outlet (OTO). |
| `physical_number` | string |  | Physical dwelling number (GWR). |
| `position` | string |  | Position on the floor, e.g. left. |
| `room_height` | number |  | Room height in m. |
| `rooms` | number |  | Rooms in steps of 0.5, e.g. 3.5. |
| `shared_use` | string |  | Shared use, e.g. garden. |
| `type` | Valore: id o codice (`apartment`, `house`, `studio`, `office`, `retail`, `commercial`, `storage`, `hobby`, `ancillary`, `garage_space`, `garage`, `outdoor_parking`, `motorbike`, `other`) |  | Unit type: id or code of atrion.master.unit.type. |
| `usage` | Valore: id o codice (`residential`, `commercial`, `mixed`) |  | Usage: id or code of atrion.master.unit.usage; default from the unit type. |
| `value_quota` | number |  | Value quota in per mille (condominium). |
