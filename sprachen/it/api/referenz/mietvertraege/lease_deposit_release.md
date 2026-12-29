---
description: "atrion API lease_deposit_release (POST /lease_deposits/{id}/release): Libera una garanzia locativa."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_release

`POST /api/atrion/v1/lease_deposits/{id}/release`

Libera una garanzia locativa. Le quote di conduttore e locatore sommano esattamente a quanto versato; nulla viene contabilizzato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_deposit_release` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease_deposit.release` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `amount_landlord` | number | sì | Ciò che trattiene il locatore, in CHF. |
| `amount_tenant` | number | sì | Ciò che riceve indietro il conduttore, in CHF. |
| `date` | date |  | Giorno della liberazione; predefinito oggi, mai nel futuro. |
