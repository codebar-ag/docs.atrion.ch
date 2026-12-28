---
description: "atrion API team_update (PATCH /teams/{id}): Modifica campi del team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_update

`PATCH /api/atrion/v1/teams/{id}`

Modifica campi del team. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `team_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `team.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore la richiesta viene eseguita di nuovo. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `clerk_user` | Valore: id o codice |  | Addetto |
| `code` | string |  | Chiave breve fissa del team, ad es. il suo numero in Rimo (``verwgebiet``). |
| `email` | string |  | E-mail |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `management_units` | Elenco di Valore: id o codice |  | Le amministrazioni per cui lavora il team. |
| `members` | Elenco di Valore: id o codice |  | Membri |
| `name` | string |  | Nome |
| `phone` | string |  | Telefono |
| `responsible_user` | Valore: id o codice |  | Responsabile |
| `sequence` | integer |  | Sequenza |
