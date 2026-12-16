---
description: "atrion API party_find_duplicates (POST /op/party.find_duplicates): Trova i possibili duplicati prima della creazione: contatti per nome normalizzato con …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_find_duplicates

`POST /api/atrion/v1/op/party.find_duplicates`

Trova i possibili duplicati prima della creazione: contatti per nome normalizzato con NPA, data di nascita o IDI, e comunioni con gli stessi membri.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `party_find_duplicates` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `party.find_duplicates` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `business_uid` | string |  | IDI, restringe il confronto dei nomi. |
| `date_of_birth` | date |  | Data di nascita, restringe il confronto dei nomi. |
| `member_ids` | Elenco di Valore: id o codice |  | Id di contatti: trova le comunioni con esattamente questi membri attuali. |
| `name` | string |  | Nome di una persona o di un'azienda. |
| `zip` | string |  | NPA, restringe il confronto dei nomi. |
