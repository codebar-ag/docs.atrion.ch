---
description: "atrion API master_team_role_create (POST /master_team_roles): Crea un ruolo nel team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_team_role_create

`POST /api/atrion/v1/master_team_roles`

Crea un ruolo nel team. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `master_team_role_create` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `master_team_role.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `code` | string | sì | Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `is_clerk` | boolean |  | Le persone con questo ruolo svolgono il lavoro quotidiano: le attività dei mandati vanno prima a loro. |
| `is_responsible` | boolean |  | Le persone con questo ruolo rispondono dei mandati del team: vengono chiamate ad attivare e ricevono per prime i promemoria. |
| `name` | string | sì | Nome |
| `sequence` | integer |  | Sequenza |
