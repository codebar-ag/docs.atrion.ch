---
description: "atrion API contact_data_report (POST /contacts/{id}/data_report): Crea le informazioni complete su una persona secondo l'art."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_data_report

`POST /api/atrion/v1/contacts/{id}/data_report`

Crea le informazioni complete su una persona secondo l'art. 25 della legge sulla protezione dei dati: titolari, tutti i dati personali, scopi, provenienza, destinatari, conservazione e modifiche. Il PDF viene archiviato presso la persona e registrato. Solo per le persone con il diritto di esportare.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `contact_data_report` |
| Diritto | atrion_privacy.group_person_export |
| Tipo | scrittura |
| Operazione | `contact.data_report` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `format` | string: `pdf`, `json` |  | pdf: la lettera e le informazioni come PDF, archiviate presso la persona. json: solo i dati, nulla viene archiviato. |
| `language` | string: `de_CH`, `fr_CH`, `it_IT`, `en_GB` |  | Lingua delle informazioni; predefinita quella del contatto. |
| `request` | uuid |  | La richiesta a cui risponde, con un'identità verificata; il PDF archiviato vi viene collegato. |
