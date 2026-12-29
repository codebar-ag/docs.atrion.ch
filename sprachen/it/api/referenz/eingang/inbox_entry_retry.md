---
description: "atrion API inbox_entry_retry (POST /inbox_entries/{id}/retry): Legge e riconosce ancora una volta in background un documento della posta in arrivo, più a …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_retry

`POST /api/atrion/v1/inbox_entries/{id}/retry`

Legge e riconosce ancora una volta in background un documento della posta in arrivo, più a fondo della prima volta: dopo un errore o se il testo o i dati sono sbagliati. I dati già inseriti restano. Rifiutato mentre viene letto, più di cinque volte al giorno per lo stesso documento e quando ne sono stati cancellati i dati di una persona anonimizzata.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `inbox_entry_retry` |
| Diritto | atrion_inbox.group_inbox |
| Tipo | scrittura |
| Operazione | `inbox_entry.retry` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
