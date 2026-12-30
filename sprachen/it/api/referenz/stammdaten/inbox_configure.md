---
description: "atrion API inbox_configure (POST /op/inbox.configure): Modifica l'indirizzo e-mail della posta in arrivo e di chi accetta le e-mail."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_configure

`POST /api/atrion/v1/op/inbox.configure`

Modifica l'indirizzo e-mail della posta in arrivo e di chi accetta le e-mail. Ciò che manca resta com'è. Solo chi amministra le impostazioni di Odoo.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `inbox_configure` |
| Diritto | base.group_system |
| Tipo | scrittura |
| Operazione | `inbox.configure` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `accept` | string: `everyone`, `partners`, `employees` |  | Di chi accetta le e-mail; «employees» solo con l'app Dipendenti di Odoo. |
| `address` | string o null |  | La parte prima della @, ad es. documenti; null: la posta in arrivo non accetta e-mail. |
