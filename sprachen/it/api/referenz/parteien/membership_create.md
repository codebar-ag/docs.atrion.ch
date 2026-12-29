---
description: "atrion API membership_create (POST /memberships): Crea un'appartenenza."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_create

`POST /api/atrion/v1/memberships`

Crea un'appartenenza. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `membership_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `membership.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `contact` | Valore: id o codice | sì | Membro |
| `date_start` | date |  | Membro dal; predefinito oggi, null: nessuno sa da quando. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `party` | Valore: id o codice | sì | Parte |
| `role` | Valore: id o codice (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Ruolo: id o codice di atrion.master.membership.role; predefinito member. |
| `share` | object o null |  | Quota come frazione come nel registro fondiario, per es. 1/3 o 50/1000; al massimo l'intero, 1/1. |
