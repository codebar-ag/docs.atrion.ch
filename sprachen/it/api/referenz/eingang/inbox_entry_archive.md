---
description: "atrion API inbox_entry_archive (POST /inbox_entries/{id}/archive): Archivia una voce della posta in arrivo."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_archive

`POST /api/atrion/v1/inbox_entries/{id}/archive`

Archivia una voce della posta in arrivo. Il record resta salvato, nulla viene eliminato, ma non può essere ripristinato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `inbox_entry_archive` |
| Diritto | atrion_inbox.group_inbox |
| Tipo | scrittura |
| Operazione | `inbox_entry.archive` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
