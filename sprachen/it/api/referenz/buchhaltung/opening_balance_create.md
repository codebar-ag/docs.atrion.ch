---
description: "atrion API opening_balance_create (POST /op/opening_balance.create): Registra i saldi di apertura dei conduttori e proprietari di un mandato in un'unica …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# opening_balance_create

`POST /api/atrion/v1/op/opening_balance.create`

Registra i saldi di apertura dei conduttori e proprietari di un mandato in un'unica registrazione contabilizzata: ciascuno sui crediti 1100 con contatto e immobile, anche gli averi, contro gli utili non distribuiti. Rifiutato finché il mandato ha saldi di apertura non stornati. atrion non fattura ancora le pigioni.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `opening_balance_create` |
| Diritto | account.group_account_user |
| Tipo | scrittura |
| Operazione | `opening_balance.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date | sì | Giorno di riferimento: i saldi valgono alla fine di questo giorno, p. es. 2026-12-31. La contabilità deve essere aperta in quel giorno. |
| `lines` | Elenco di object | sì | I saldi, uno per conto. |
| `mandate` | uuid | sì | Mandato: il suo id. |
| `total` | number |  | Totale di controllo in CHF: la somma degli importi di tutte le righe. Se indicato, deve corrispondere, altrimenti non viene registrato nulla. |
