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
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `merge_ids` | Elenco di integer | sì | Id dei duplicati uniti in esso, uno o due. Vengono poi eliminati. |
