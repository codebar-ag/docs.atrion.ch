---
description: "atrion API batch (POST /batch): Eseguire fino a 500 operazioni"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# batch

`POST /api/atrion/v1/batch`

Le voci vengono eseguite in ordine, ognuna nel proprio savepoint: una voce non riuscita non ferma le altre. Un risultato per voce. Un limite di richieste conta il lotto una sola volta. Con una Idempotency-Key lo stesso gruppo si può inviare di nuovo: le voci riuscite non vengono eseguite due volte, i loro risultati tornano; quelle fallite vengono riprovate e ciò che legge soltanto viene riletto.

| Proprietà | Valore |
|---|---|
| Strumento MCP | solo REST |
| Diritto | secondo l'operazione |
| Tipo | – |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `dry_run_session` | string |  | Solo con dry_run: la stessa chiave in ogni lotto di una prova. Un lotto successivo riconosce allora come duplicati i contatti che uno precedente avrebbe creato. |
| `entries` | Elenco di object | sì |  |
