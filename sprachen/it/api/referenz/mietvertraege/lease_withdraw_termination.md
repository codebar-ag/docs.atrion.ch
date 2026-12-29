---
description: "atrion API lease_withdraw_termination (POST /leases/{id}/withdraw_termination): Ritira la disdetta di un contratto ancora in corso: contratto, conduttore e …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_withdraw_termination

`POST /api/atrion/v1/leases/{id}/withdraw_termination`

Ritira la disdetta di un contratto ancora in corso: contratto, conduttore e occupazione dell'oggetto proseguono come prima. Rifiutato non appena l'oggetto è di nuovo locato. La disdetta ritirata resta nella cronologia.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_withdraw_termination` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease.withdraw_termination` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `linked_leases` | Elenco di uuid |  | Contratti collegati la cui disdetta viene anch'essa ritirata. |
| `reason` | string | sì | Perché la disdetta viene ritirata. |
