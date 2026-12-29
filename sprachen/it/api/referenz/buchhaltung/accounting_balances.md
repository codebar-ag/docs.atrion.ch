---
description: "atrion API accounting_balances (POST /op/accounting.balances): Il saldo di ogni conto di un mandato a una data, con dare e avere di un periodo; contano solo …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# accounting_balances

`POST /api/atrion/v1/op/accounting.balances`

Il saldo di ogni conto di un mandato a una data, con dare e avere di un periodo; contano solo le registrazioni confermate.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `accounting_balances` |
| Diritto | account.group_account_invoice |
| Tipo | lettura |
| Operazione | `accounting.balances` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_from` | date |  | Primo giorno del periodo; per ricavi e costi il primo giorno dell'esercizio. Senza indicazione tutto dall'inizio. |
| `date_to` | date |  | Ultimo giorno del periodo; predefinito oggi. |
| `mandate` | uuid |  | Mandato; senza indicazione la contabilità della società di amministrazione. |
