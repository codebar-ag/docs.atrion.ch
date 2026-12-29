---
description: "atrion API accounting_open_items (POST /op/accounting.open_items): Ciò che è aperto oggi, per contatto: crediti o debiti di un mandato."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# accounting_open_items

`POST /api/atrion/v1/op/accounting.open_items`

Ciò che è aperto oggi, per contatto: crediti o debiti di un mandato. Le singole partite sono in journal_item.search (reconciled false) e le fatture in journal_entry.search (payment_state).

| Proprietà | Valore |
|---|---|
| Strumento MCP | `accounting_open_items` |
| Diritto | account.group_account_invoice |
| Tipo | lettura |
| Operazione | `accounting.open_items` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `mandate` | uuid |  | Mandato; senza indicazione la contabilità della società di amministrazione. |
| `overdue` | boolean |  | True: solo ciò che era scaduto prima di oggi. |
| `side` | string: `receivable`, `payable` | sì | receivable: ciò che altri devono, per es. conduttori e proprietari; payable: ciò che è dovuto ai fornitori. |
