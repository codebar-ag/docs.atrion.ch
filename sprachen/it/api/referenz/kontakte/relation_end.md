---
description: "atrion API relation_end (POST /relations/{id}/end): Termina una relazione a una data, con un motivo."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_end

`POST /api/atrion/v1/relations/{id}/end`

Termina una relazione a una data, con un motivo. La relazione resta nella cronologia.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `relation_end` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `relation.end` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date | sì | Ultimo giorno della relazione. |
| `end_reason` | Valore: id o codice (`lifted`, `revoked`, `death`, `separation`, `other`) | sì | Perché termina: id o codice di atrion.master.relation.end.reason. |
