---
description: "atrion API mandate_bank_account_confirm (POST /mandate_bank_accounts/{id}/confirm): Conferma come autentico un conto di un mandato, affinché Odoo registri …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_bank_account_confirm

`POST /api/atrion/v1/mandate_bank_accounts/{id}/confirm`

Conferma come autentico un conto di un mandato, affinché Odoo registri fatture con esso: confronta prima l'IBAN con un documento della banca e indica quello confrontato. Rifiutato se il conto ha un altro IBAN, per un conto intestato a un altro nome e per uno non più in uso. Richiede il ruolo atrion Administrator o il diritto «Convalida conto bancario».

| Proprietà | Valore |
|---|---|
| Strumento MCP | `mandate_bank_account_confirm` |
| Diritto | account.group_validate_bank_account |
| Tipo | scrittura |
| Operazione | `mandate_bank_account.confirm` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `iban` | string | sì | L'IBAN confrontato con il documento della banca, con o senza spazi. |
