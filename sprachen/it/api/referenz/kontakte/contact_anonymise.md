---
description: "atrion API contact_anonymise (POST /contacts/{id}/anonymise): Cancella definitivamente i dati personali di un contatto (art."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_anonymise

`POST /api/atrion/v1/contacts/{id}/anonymise`

Cancella definitivamente i dati personali di un contatto (art. 32 LPD): nome, indirizzi, comunicazione, conti bancari e cronologia vengono svuotati e il contatto viene archiviato. Rifiutato finché un utilizzo è in corso o dura un termine di conservazione. Solo per le persone con il diritto atrion Administrator, e solo quando la funzione è attivata nelle impostazioni.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `contact_anonymise` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `contact.anonymise` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `number` | string | sì | Il numero del contatto, per confermare: l'operazione è irreversibile. |
| `request` | uuid | sì | La richiesta di cancellazione della persona, con un'identità verificata. |
