---
description: "atrion API opening_balance_reverse (POST /journal_entries/{id}/reverse): Storna i saldi di apertura di un mandato, l'unico modo per correggerli, e …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# opening_balance_reverse

`POST /api/atrion/v1/journal_entries/{id}/reverse`

Storna i saldi di apertura di un mandato, l'unico modo per correggerli, e restituisce lo storno; entrambe le registrazioni restano. Ciò che era compensato con essi è di nuovo aperto. Poi si possono registrare quelli corretti.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `opening_balance_reverse` |
| Diritto | account.group_account_user |
| Tipo | scrittura |
| Operazione | `opening_balance.reverse` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date |  | Giorno dello storno; predefinito il giorno della registrazione, mai prima. |
| `reason` | string | sì | Perché i saldi erano sbagliati. |
