---
description: "atrion API lease_hand_over_initial_form (POST /leases/{id}/hand_over_initial_form): Registra il giorno in cui i conduttori hanno ricevuto il modulo …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_hand_over_initial_form

`POST /api/atrion/v1/leases/{id}/hand_over_initial_form`

Registra il giorno in cui i conduttori hanno ricevuto il modulo ufficiale, al più tardi alla consegna dell'oggetto. Il modulo deve essere archiviato presso il contratto.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_hand_over_initial_form` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease.hand_over_initial_form` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date | sì | Giorno in cui i conduttori hanno ricevuto il modulo: non nel futuro e non prima che atrion lo abbia compilato. |
