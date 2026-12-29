---
description: "atrion API lease_deposit_reopen (POST /lease_deposits/{id}/reopen): Annulla la liberazione di una garanzia registrata per errore, con un motivo."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_reopen

`POST /api/atrion/v1/lease_deposits/{id}/reopen`

Annulla la liberazione di una garanzia registrata per errore, con un motivo.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_deposit_reopen` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease_deposit.reopen` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `reason` | string | sì | Perché la liberazione viene annullata. |
