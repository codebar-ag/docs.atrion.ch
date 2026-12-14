---
description: "atrion API team_update (PATCH /teams/{id}): Modifica campi del team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_update

`PATCH /api/atrion/v1/teams/{id}`

Modifica campi del team. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `team_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `team.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `code` | string |  | Chiave breve fissa del team, ad es. il suo numero in Rimo (``verwgebiet``). |
| `name` | string |  | Nome |
| `sequence` | integer |  | Sequenza |
| `responsible_user` | Valore: id o codice |  | Responsabile |
| `clerk_user` | Valore: id o codice |  | Addetto |
| `members` | Elenco di Valore: id o codice |  | Membri |
| `management_units` | Elenco di Valore: id o codice |  | Le amministrazioni per cui lavora il team. |
| `phone` | string |  | Telefono |
| `email` | string |  | E-mail |
