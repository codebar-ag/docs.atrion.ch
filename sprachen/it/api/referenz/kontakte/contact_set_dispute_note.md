---
description: "atrion API contact_set_dispute_note (POST /contacts/{id}/set_dispute_note): Contrassegna dati di un contatto come contestati; null rimuove il contrassegno."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_set_dispute_note

`POST /api/atrion/v1/contacts/{id}/set_dispute_note`

Contrassegna dati di un contatto come contestati; null rimuove il contrassegno. È la menzione di contestazione dell'art. 32 cpv. 3 LPD, per dati la cui esattezza non può essere provata, o che devono essere conservati benché la persona ne chieda la cancellazione.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `contact_set_dispute_note` |
| Diritto | atrion_privacy.group_person_export |
| Tipo | scrittura |
| Operazione | `contact.set_dispute_note` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `note` | string o null | sì | Che cosa contesta la persona; null rimuove il contrassegno. |
