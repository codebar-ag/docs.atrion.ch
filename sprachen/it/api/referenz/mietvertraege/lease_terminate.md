---
description: "atrion API lease_terminate (POST /leases/{id}/terminate): Disdice un contratto attivo con i contratti collegati indicati, tutti o nessuno: il conduttore e …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_terminate

`POST /api/atrion/v1/leases/{id}/terminate`

Disdice un contratto attivo con i contratti collegati indicati, tutti o nessuno: il conduttore e l'occupazione dell'oggetto terminano a date_end. Un contratto in bozza il cui date_end è nel passato viene attivato e disdetto in un solo passo: occupa l'oggetto solo da date_start a date_end, quindi si può registrare anche se l'oggetto è stato nel frattempo riaffittato; è richiesto anche ciò che richiede lease.activate. Chi ha dato la disdetta, il giorno della ricezione, il modulo ufficiale e il consenso possono essere ignoti o omessi solo se date_end è nel passato, con una giustificazione. Per i contratti collegati che proseguono da soli, vedere termination_hint nella risposta. Annullare con lease.withdraw_termination.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_terminate` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease.terminate` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date | sì | Ultimo giorno del contratto. |
| `date_received` | date |  | Giorno della ricezione; in caso di comune accordo il giorno dell'accordo. |
| `date_received_partner` | date |  | Abitazione familiare disdetta dal locatore: giorno della ricezione da parte del coniuge o partner (art. 266n CO). |
| `date_sent` | date |  | Giorno dell'invio; il termine di disdetta decorre da esso finché date_received è aperto. |
| `justification` | string |  | Perché il contratto termina in un giorno diverso da uno ordinario, o perché dettagli di una disdetta passata non sono noti; in tal caso obbligatorio. |
| `kind` | string: `ordinary`, `extraordinary`, `early_return` |  | Tipo di disdetta. |
| `linked_leases` | Elenco di uuid |  | Contratti collegati che terminano lo stesso giorno; nessuno se omesso. lease.termination_proposal li indica. |
| `official_form` | string: `yes`, `no`, `unknown` |  | Se il locatore ha usato il modulo ufficiale del Cantone (abitazioni, locali commerciali e ciò che vi è collegato). no viene rifiutato, la disdetta sarebbe nulla. |
| `partner_consent` | string: `yes`, `no`, `unknown` |  | Abitazione familiare disdetta dal conduttore: se il coniuge o partner acconsente. no viene rifiutato. |
| `reason` | Valore: id o codice (`relocation`, `dwelling_too_small`, `dwelling_too_large`, `rent_too_high`, `home_purchase`, `separation`, `care_home`, `death`, `defects`, `business_closed`, `own_use`, `renovation`, `sale`, `payment_default`, `breach_of_duty`, `important_reason`, `bankruptcy`, `other`, `unknown`) | sì | Motivo: id o codice di atrion.master.lease.termination.reason. |
| `terminated_by` | string: `tenant`, `landlord`, `mutual`, `unknown` | sì | Chi dà la disdetta. unknown solo se il contratto è già terminato. |
