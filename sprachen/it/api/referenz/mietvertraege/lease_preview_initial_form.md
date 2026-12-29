---
description: "atrion API lease_preview_initial_form (POST /leases/{id}/preview_initial_form): Compila il modulo ufficiale per la pigione iniziale di un contratto e …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_preview_initial_form

`POST /api/atrion/v1/leases/{id}/preview_initial_form`

Compila il modulo ufficiale per la pigione iniziale di un contratto e restituisce il PDF o tutto ciò che manca. Non salva nulla; lease.file_initial_form lo archivia.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_preview_initial_form` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `lease.preview_initial_form` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `language` | string: `de`, `fr` |  | Lingua del modulo se il Cantone ne ha più d'una; predefinita la prima. |
