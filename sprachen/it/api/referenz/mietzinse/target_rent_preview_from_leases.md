---
description: "atrion API target_rent_preview_from_leases (POST /op/target_rent.preview_from_leases): Mostra quali pigioni teoriche creerebbe …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_preview_from_leases

`POST /api/atrion/v1/op/target_rent.preview_from_leases`

Mostra quali pigioni teoriche creerebbe target_rent.create_from_leases e quali oggetti lascia come sono e perché. Non salva nulla.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `target_rent_preview_from_leases` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `target_rent.preview_from_leases` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `mandate` | uuid |  | Solo gli oggetti di questo mandato. |
| `property` | uuid |  | Solo gli oggetti di questo immobile. |
| `units` | Elenco di uuid |  | Solo questi oggetti; senza units, property e mandate tutti quelli che puoi vedere. |
