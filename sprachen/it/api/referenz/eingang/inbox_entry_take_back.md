---
description: "atrion API inbox_entry_take_back (POST /inbox_entries/{id}/take_back): Riprende un documento archiviato nella posta in arrivo, per esempio se è stato …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_take_back

`POST /api/atrion/v1/inbox_entries/{id}/take_back`

Riprende un documento archiviato nella posta in arrivo, per esempio se è stato archiviato nel mandato sbagliato: nessun record lo mostra più, il suo riferimento resta. Una nuova versione non viene ripresa.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `inbox_entry_take_back` |
| Diritto | atrion_inbox.group_inbox |
| Tipo | scrittura |
| Operazione | `inbox_entry.take_back` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
