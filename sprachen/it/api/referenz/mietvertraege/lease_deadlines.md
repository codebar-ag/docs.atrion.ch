---
description: "atrion API lease_deadlines (POST /op/lease.deadlines): Elenca le scadenze dei contratti attivi: il giorno per cui è stata data la disdetta, la fine di una …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deadlines

`POST /api/atrion/v1/op/lease.deadlines`

Elenca le scadenze dei contratti attivi: il giorno per cui è stata data la disdetta, la fine di una durata determinata e di una durata minima. Al massimo 500, la prossima per prima; total le conta tutte.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_deadlines` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `lease.deadlines` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore la richiesta viene eseguita di nuovo. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_from` | date |  | Scadenze da questo giorno; predefinito oggi. |
| `date_until` | date |  | Scadenze fino a questo giorno. |
| `kinds` | Elenco di string: `terminated`, `fixed_end`, `min_end_tenant`, `min_end_landlord` |  | Solo questi tipi. |
| `mandate` | uuid |  | Solo i contratti di questo mandato. |
| `property` | uuid |  | Solo i contratti di questo immobile. |
