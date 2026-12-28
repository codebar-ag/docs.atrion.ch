---
description: "atrion API contact_anonymise_preview (POST /contacts/{id}/anonymise_preview): Mostra che cosa svuoterebbe l'anonimizzazione di un contatto, che cosa resta e …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_anonymise_preview

`POST /api/atrion/v1/contacts/{id}/anonymise_preview`

Mostra che cosa svuoterebbe l'anonimizzazione di un contatto, che cosa resta e perché, e ogni motivo che la impedisce (contratto in corso, conservazione di un mandato). Non modifica nulla.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `contact_anonymise_preview` |
| Diritto | atrion Administrator |
| Tipo | lettura |
| Operazione | `contact.anonymise_preview` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
