---
description: "atrion API zefix_lookup (POST /op/zefix.lookup): I dettagli di una voce ZEFIX tramite il suo IDI, con l'indirizzo della sede e, per un'azienda ripresa, le …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# zefix_lookup

`POST /api/atrion/v1/op/zefix.lookup`

I dettagli di una voce ZEFIX tramite il suo IDI, con l'indirizzo della sede e, per un'azienda ripresa, le aziende che le succedono. Usa l'accesso impostato in atrion; non modifica nulla.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `zefix_lookup` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `zefix.lookup` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `uid` | string | sì | IDI, CHE-123.456.789. |
