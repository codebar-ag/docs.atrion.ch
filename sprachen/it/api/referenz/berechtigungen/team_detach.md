---
description: "atrion API team_detach (POST /teams/{id}/detach): Rimuove un team da un mandato o da un'amministrazione: i suoi membri non lo vedono più, a meno che un …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_detach

`POST /api/atrion/v1/teams/{id}/detach`

Rimuove un team da un mandato o da un'amministrazione: i suoi membri non lo vedono più, a meno che un altro team o un'altra assegnazione lo permetta. Non assegnato: non cambia nulla.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `team_detach` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `team.detach` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `management_unit` | Valore: id o codice |  | L'amministrazione con tutti i suoi mandati: id o codice. Indica questo o mandate; solo atrion Administrator. |
| `mandate` | Valore: id o codice |  | Il mandato: il suo id. Indica questo o management_unit. |
