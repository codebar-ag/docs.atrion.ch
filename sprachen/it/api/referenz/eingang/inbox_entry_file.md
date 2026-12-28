---
description: "atrion API inbox_entry_file (POST /inbox_entries/{id}/file): Archivia un documento della posta in arrivo nei suoi record, con un riferimento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_file

`POST /api/atrion/v1/inbox_entries/{id}/file`

Archivia un documento della posta in arrivo nei suoi record, con un riferimento. Rifiutato finché manca qualcosa (vedi missing in inbox_entry.read). Da quel momento è un documento (document.read) del suo mandato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `inbox_entry_file` |
| Diritto | atrion_inbox.group_inbox |
| Tipo | scrittura |
| Operazione | `inbox_entry.file` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
