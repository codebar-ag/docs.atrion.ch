---
description: "atrion API lease_activate (POST /leases/{id}/activate): Attiva un contratto in bozza insieme ai contratti collegati ancora in bozza, tutti o nessuno."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_activate

`POST /api/atrion/v1/leases/{id}/activate`

Attiva un contratto in bozza insieme ai contratti collegati ancora in bozza, tutti o nessuno. Restituisce in una volta tutto ciò che manca. Un contratto già terminato si registra invece con lease.terminate.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_activate` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease.activate` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
