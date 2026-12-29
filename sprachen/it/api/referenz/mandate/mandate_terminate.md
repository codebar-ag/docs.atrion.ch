---
description: "atrion API mandate_terminate (POST /mandates/{id}/terminate): Disdice un mandato attivo per date_end, l'ultimo giorno della sua amministrazione."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Disdice un mandato attivo per date_end, l'ultimo giorno della sua amministrazione. Nessun immobile vi resta amministrato: terminali prima o con end_properties. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `mandate_terminate` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `mandate.terminate` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date | sì | Ultimo giorno dell'amministrazione. |
| `end_properties` | boolean |  | True: gli immobili ancora in bozza o attivi terminano con il mandato, a date_end. Senza questa indicazione un mandato con tali immobili viene rifiutato, e la risposta li indica. |
| `hand_over_leases` | boolean |  | Con end_properties, come in property.end: true consegna i contratti che continuano alla prossima amministrazione; senza, impediscono la disdetta. |
| `termination_date` | date | sì | Giorno in cui è stata data la disdetta. |
| `termination_reason` | Valore: id o codice (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | sì | Perché il mandato termina: id o codice; unknown per i dati precedenti importati. |
