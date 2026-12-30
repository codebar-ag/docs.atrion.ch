---
description: "atrion API house_knowledge_update (PATCH /house_knowledge/{id}): Modifica campi del testo delle regole interne."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# house_knowledge_update

`PATCH /api/atrion/v1/house_knowledge/{id}`

Modifica campi del testo delle regole interne. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `house_knowledge_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `house_knowledge.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date |  | Il giorno in cui il testo era corretto. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `management_unit` | Valore: id o codice |  | Solo le persone i cui team lavorano per questa amministrazione ne ricevono risposte. |
| `name` | string |  | Titolo |
| `text` | string |  | Testo |
