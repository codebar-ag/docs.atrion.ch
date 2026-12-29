---
description: "atrion API property_end (POST /properties/{id}/end): Termina un immobile in bozza o attivo in un giorno, con un motivo: la sua occupazione e la sua …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_end

`POST /api/atrion/v1/properties/{id}/end`

Termina un immobile in bozza o attivo in un giorno, con un motivo: la sua occupazione e la sua proprietà terminano lo stesso giorno; una fine futura è solo registrata fino ad allora. property.reactivate annulla la fine; si archivia dopo. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `property_end` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `property.end` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date | sì | Ultimo giorno dell'amministrazione dell'immobile. Un giorno passato lo termina subito. Con oggi o un giorno successivo mantiene il suo stato fino a quel giorno compreso ed è gestito come al solito, solo che dopo quel giorno non inizia più nulla; termina la notte dopo. Indicato di nuovo, il giorno si sposta. |
| `hand_over_leases` | boolean |  | True: i contratti che allora continuano dopo date_end passano alla prossima amministrazione. Qui terminano a date_end senza disdetta (contratto: handed_over); i contratti in bozza o con inizio successivo vengono archiviati. Senza questa indicazione tali contratti impediscono la fine, e la risposta li indica. |
| `reason` | string | sì | Perché termina, p. es. vendita o demolizione. |
