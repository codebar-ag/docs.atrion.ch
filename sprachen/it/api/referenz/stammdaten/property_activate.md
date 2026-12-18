---
description: "atrion API property_activate (POST /properties/{id}/activate): Activates a property in draft: its mandate is active and its address complete."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_activate

`POST /api/atrion/v1/properties/{id}/activate`

Activates a property in draft: its mandate is active and its address complete. Returns all missing data at once. Only atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `property_activate` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `property.activate` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
