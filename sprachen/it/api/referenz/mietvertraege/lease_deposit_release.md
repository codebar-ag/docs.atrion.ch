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
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date |  | Giorno della liberazione; predefinito oggi, mai nel futuro. |
| `amount_tenant` | number | sì | Ciò che riceve indietro il conduttore, in CHF. |
| `amount_landlord` | number | sì | Ciò che trattiene il locatore, in CHF. |
