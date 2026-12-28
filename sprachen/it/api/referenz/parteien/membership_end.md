---
description: "atrion API membership_end (POST /memberships/{id}/end): Termina un'appartenenza a una data con un motivo, facoltativamente con un successore."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_end

`POST /api/atrion/v1/memberships/{id}/end`

Termina un'appartenenza a una data con un motivo, facoltativamente con un successore. L'appartenenza resta nello storico.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `membership_end` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `membership.end` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date | sì | Ultimo giorno dell'appartenenza. |
| `end_reason` | Valore: id o codice (`sale`, `death`, `divorce`, `left`, `other`) | sì | Perché termina: id o codice di atrion.master.membership.end.reason. |
| `successor` | object |  | Chi subentra dal giorno dopo date_end. Necessario quando la parte scenderebbe altrimenti sotto il suo minimo: ogni parte mantiene almeno un membro, una comunione quanti ne chiede il suo tipo. |
| `successor.contact` | uuid | sì | Id del contatto che subentra. |
| `successor.role` | Valore: id o codice (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Ruolo: id o codice; per default il ruolo dell'appartenenza terminata. |
| `successor.share` | object o null |  | Quota come frazione come nel registro fondiario, per es. 1/3 o 50/1000; al massimo l'intero, 1/1. |
