---
description: "atrion API contact_merge (POST /contacts/{id}/merge): Unisce i duplicati in un solo contatto con l'unione di Odoo: appartenenze, indirizzi, comunicazioni, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_merge

`POST /api/atrion/v1/contacts/{id}/merge`

Unisce i duplicati in un solo contatto con l'unione di Odoo: appartenenze, indirizzi, comunicazioni, conti bancari, mandati e storico passano al contatto che resta, i duplicati vengono eliminati. I loro numeri e chiavi di importazione restano a esso, così un'importazione successiva non li ricrea. Rifiutato finché due di essi sono membri della stessa parte nello stesso periodo. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `contact_merge` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `contact.merge` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `merge_ids` | Elenco di uuid | sì | Id dei duplicati uniti in esso, uno o due. Vengono poi eliminati. |
