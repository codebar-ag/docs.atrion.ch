---
description: "atrion API privacy_request_read (GET /privacy_requests/{id}): Legge una richiesta di protezione dei dati tramite il suo id, con tutti i campi che l'API mostra."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_read

`GET /api/atrion/v1/privacy_requests/{id}`

Legge una richiesta di protezione dei dati tramite il suo id, con tutti i campi che l'API mostra.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `privacy_request_read` |
| Diritto | atrion_privacy.group_person_export |
| Tipo | lettura |
| Operazione | `privacy_request.read` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
