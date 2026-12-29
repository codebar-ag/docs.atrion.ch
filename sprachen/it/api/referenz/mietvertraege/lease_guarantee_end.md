---
description: "atrion API lease_guarantee_end (POST /lease_guarantees/{id}/end): Termina una fideiussione a una data, con un motivo."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_end

`POST /api/atrion/v1/lease_guarantees/{id}/end`

Termina una fideiussione a una data, con un motivo. Resta nella cronologia del contratto.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_guarantee_end` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease_guarantee.end` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date | sì | Ultimo giorno della fideiussione. |
| `end_reason` | Valore: id o codice (`agreed`, `lease_ended`, `replaced`, `released`, `death`, `other`) | sì | Perché termina: id o codice, per es. released o lease_ended. |
