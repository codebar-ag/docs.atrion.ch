---
description: "atrion API batch (POST /batch): Eseguire fino a 500 operazioni"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# batch

`POST /api/atrion/v1/batch`

Le voci vengono eseguite in ordine, ognuna nel proprio savepoint: una voce non riuscita non ferma le altre. Un risultato per voce. Un limite di richieste conta il lotto una sola volta.

| Proprietà | Valore |
|---|---|
| Strumento MCP | solo REST |
| Diritto | secondo l'operazione |
| Tipo | – |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `entries` | Elenco di object | sì |  |
| `import_run` | integer |  | Id di un'esecuzione di importazione in corso: ogni voce vi appartiene. Come l'header atrion-Import-Run. |
