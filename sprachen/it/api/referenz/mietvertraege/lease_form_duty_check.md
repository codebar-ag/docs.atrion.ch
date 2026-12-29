---
description: "atrion API lease_form_duty_check (POST /op/lease_form_duty.check): Indica se un contratto di questo oggetto firmato in un certo giorno richiede il modulo …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_form_duty_check

`POST /api/atrion/v1/op/lease_form_duty.check`

Indica se un contratto di questo oggetto firmato in un certo giorno richiede il modulo ufficiale per la pigione iniziale (art. 270 cpv. 2 CO) e quale modulo è valido. Non modifica nulla.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_form_duty_check` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `lease_form_duty.check` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_signed` | date |  | Giorno della firma del contratto; predefinito oggi. È decisivo questo, non l'inizio. |
| `unit` | uuid | sì | Oggetto: il suo id. |
