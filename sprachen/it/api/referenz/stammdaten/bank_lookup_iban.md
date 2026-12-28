---
description: "atrion API bank_lookup_iban (POST /op/bank.lookup_iban): Trova la banca di un IBAN svizzero o del Liechtenstein nell'anagrafica bancaria di SIX: la voce del …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# bank_lookup_iban

`POST /api/atrion/v1/op/bank.lookup_iban`

Trova la banca di un IBAN svizzero o del Liechtenstein nell'anagrafica bancaria di SIX: la voce del suo IID, la banca i cui dati valgono (la succeditrice di una banca fusa, la titolare di un QR-IID) e un avviso per QR-IBAN e banche fuse, non valide o sconosciute. Non modifica nulla.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `bank_lookup_iban` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `bank.lookup_iban` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `iban` | string | sì | IBAN o QR-IBAN, con o senza spazi. |
