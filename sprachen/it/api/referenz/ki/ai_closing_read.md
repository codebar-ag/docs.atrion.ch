---
description: "atrion API ai_closing_read (GET /ai_closings/{id}): Legge un giustificativo mensile dell'utilizzo dell'IA tramite il suo id, con tutti i campi che l'API mostra."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_closing_read

`GET /api/atrion/v1/ai_closings/{id}`

Legge un giustificativo mensile dell'utilizzo dell'IA tramite il suo id, con tutti i campi che l'API mostra.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_closing_read` |
| Diritto | atrion Administrator |
| Tipo | lettura |
| Operazione | `ai_closing.read` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
