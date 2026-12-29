---
description: "atrion API relation_create (POST /relations): Crea una relazione."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_create

`POST /api/atrion/v1/relations`

Crea una relazione. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `relation_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `relation.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `contact` | Valore: id o codice | sì | Il contatto rappresentato, p. es. la persona sotto curatela: il suo id. |
| `correspondence_to` | string: `person`, `representative`, `both` |  | Chi riceve la posta del contatto: person, representative o both; predefinito secondo il tipo. |
| `date_start` | date |  | Da; predefinito oggi. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `note` | string |  | Nota |
| `reference` | string |  | Base, p. es. decisione dell'APMA del 12.02.2027 o procura del 10.05.2024. |
| `related_contact` | Valore: id o codice | sì | Il rappresentante, p. es. il curatore: il suo id. |
| `relation_type` | Valore: id o codice (`deputy`, `guardian`, `parents`, `attorney`, `executor`, `spouse`, `registered_partner`, `life_partner`) | sì | Tipo: id o codice di atrion.master.relation.type, p. es. deputy. |
| `scope` | string: `post`, `legal` |  | post (solo posta) o legal (rappresenta legalmente); predefinito secondo il tipo. Solo a titolo informativo. |
