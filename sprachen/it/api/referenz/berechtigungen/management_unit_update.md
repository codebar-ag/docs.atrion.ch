---
description: "atrion API management_unit_update (PATCH /management_units/{id}): Modifica campi dell'amministrazione."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_update

`PATCH /api/atrion/v1/management_units/{id}`

Modifica campi dell'amministrazione. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `management_unit_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `management_unit.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `address_contact` | Valore: id o codice |  | Indirizzo e mittente delle lettere di questa amministrazione. |
| `code` | string |  | Chiave tecnica fissa; senza di essa l'amministrazione riceve il prossimo numero libero (valore iniziale nelle impostazioni). |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `name` | string |  | Nome |
| `sequence` | integer |  | Sequenza |
| `teams` | Elenco di Valore: id o codice |  | I team che lavorano per questa amministrazione. |
| `users` | Elenco di Valore: id o codice |  | Gli atrion User che vedono i mandati di questa amministrazione. |
