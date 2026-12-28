---
description: "atrion API master_data_lists (POST /op/master_data.lists): Restituisce tutti gli elenchi di dati di base di atrion in una volta: per elenco i suoi valori …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_data_lists

`POST /api/atrion/v1/op/master_data.lists`

Restituisce tutti gli elenchi di dati di base di atrion in una volta: per elenco i suoi valori con id, codice, etichette in tedesco, francese, italiano e inglese, posizione e indicatore attivo. L'importatore vi verifica le sue corrispondenze di codici.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `master_data_lists` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `master_data.lists` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
