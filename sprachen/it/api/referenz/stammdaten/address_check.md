---
description: "atrion API address_check (POST /op/address.check): Verifica indirizzi nell'elenco delle vie della Posta: NPA, via e numero civico, tollerando abbreviazioni …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_check

`POST /api/atrion/v1/op/address.check`

Verifica indirizzi nell'elenco delle vie della Posta: NPA, via e numero civico, tollerando abbreviazioni (Str., St.), accenti e piccoli errori di battitura, con la grafia della Posta. Non modifica nulla. Rifiutato (rule-violation) finché l'elenco delle vie della Posta non è caricato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `address_check` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `address.check` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `items` | Elenco di object | sì | Gli indirizzi, al massimo 500. |
