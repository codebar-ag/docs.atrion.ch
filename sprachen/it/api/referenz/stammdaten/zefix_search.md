---
description: "atrion API zefix_search (POST /op/zefix.search): Cerca in ZEFIX, l'indice centrale delle ditte dei registri di commercio svizzeri, per nome o IDI."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# zefix_search

`POST /api/atrion/v1/op/zefix.search`

Cerca in ZEFIX, l'indice centrale delle ditte dei registri di commercio svizzeri, per nome o IDI. Usa l'accesso impostato in atrion; non modifica nulla. Per aggiornare un'azienda da una voce usare contact.update_from_zefix.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `zefix_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `zefix.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `active_only` | boolean |  | Solo le voci non cancellate. |
| `query` | string | sì | Nome (almeno tre caratteri, l'inizio del nome) o IDI (CHE-123.456.789). |
