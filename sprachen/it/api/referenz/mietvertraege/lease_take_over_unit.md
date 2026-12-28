---
description: "atrion API lease_take_over_unit (POST /leases/{id}/take_over_unit): Riprende di nuovo denominazione, locali accessori, uso comune e nota dell'oggetto in un …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_take_over_unit

`POST /api/atrion/v1/leases/{id}/take_over_unit`

Riprende di nuovo denominazione, locali accessori, uso comune e nota dell'oggetto in un contratto attivo, per es. dopo la correzione di un numero di cantina sbagliato sull'oggetto. L'attivazione li riprende una volta.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_take_over_unit` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease.take_over_unit` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
