---
description: "atrion API lease_termination_proposal (POST /leases/{id}/termination_proposal): Ciò che serve per la disdetta di un contratto prima di registrarla: la …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_termination_proposal

`POST /api/atrion/v1/leases/{id}/termination_proposal`

Ciò che serve per la disdetta di un contratto prima di registrarla: la prossima fine possibile dal giorno della ricezione, il termine di disdetta, le scadenze e la durata minima, ciò che la legge richiede e i contratti collegati che dovrebbero terminare con esso. Non salva nulla.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_termination_proposal` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `lease.termination_proposal` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_received` | date |  | Giorno della ricezione; in caso di comune accordo il giorno dell'accordo. |
| `date_received_partner` | date |  | Abitazione familiare disdetta dal locatore: giorno della ricezione da parte del coniuge o partner (art. 266n CO). |
| `date_sent` | date |  | Giorno dell'invio; il termine di disdetta decorre da esso finché date_received è aperto. |
| `terminated_by` | string: `tenant`, `landlord`, `mutual`, `unknown` | sì | Chi dà la disdetta. unknown solo se il contratto è già terminato. |
