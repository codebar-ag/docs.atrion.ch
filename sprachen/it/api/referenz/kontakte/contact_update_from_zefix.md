---
description: "atrion API contact_update_from_zefix (POST /contacts/{id}/update_from_zefix): Aggiorna un'azienda da ZEFIX, l'indice centrale delle ditte dei registri di …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_update_from_zefix

`POST /api/atrion/v1/contacts/{id}/update_from_zefix`

Aggiorna un'azienda da ZEFIX, l'indice centrale delle ditte dei registri di commercio svizzeri: tramite il suo IDI, altrimenti tramite il nome quando esattamente una voce porta esattamente quel nome. Scrive nome, IDI, numero di registro di commercio, forma giuridica, indirizzo e stato nel registro; l'aggiornamento è registrato sul contatto. Non trovato se ZEFIX non ha una tale voce; rifiutato per una persona di contatto o se l'accesso ZEFIX non è impostato nelle impostazioni.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `contact_update_from_zefix` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `contact.update_from_zefix` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
