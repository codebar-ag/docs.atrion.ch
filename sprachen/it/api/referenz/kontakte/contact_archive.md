---
description: "atrion API contact_archive (POST /contacts/{id}/archive): Archivia un contatto."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_archive

`POST /api/atrion/v1/contacts/{id}/archive`

Archivia un contatto. Il record resta salvato e può essere ripristinato; nulla viene eliminato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `contact_archive` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `contact.archive` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
