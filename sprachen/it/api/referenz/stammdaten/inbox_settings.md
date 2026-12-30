---
description: "atrion API inbox_settings (POST /op/inbox.settings): Mostra l'indirizzo e-mail della posta in arrivo e di chi accetta le e-mail."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_settings

`POST /api/atrion/v1/op/inbox.settings`

Mostra l'indirizzo e-mail della posta in arrivo e di chi accetta le e-mail. Solo chi amministra le impostazioni di Odoo.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `inbox_settings` |
| Diritto | base.group_system |
| Tipo | lettura |
| Operazione | `inbox.settings` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
