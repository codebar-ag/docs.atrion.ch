---
description: "atrion API price_index_read (GET /price_indexes/{id}): Legge un valore dell'indice dei prezzi al consumo tramite il suo id, con tutti i campi che l'API mostra."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_read

`GET /api/atrion/v1/price_indexes/{id}`

Legge un valore dell'indice dei prezzi al consumo tramite il suo id, con tutti i campi che l'API mostra.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `price_index_read` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `price_index.read` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
