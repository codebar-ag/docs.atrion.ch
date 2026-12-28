---
description: "atrion API occupancy_split_vacancy (POST /units/{id}/split_vacancy): Modifica lo sfitto di un oggetto da un giorno: lo sfitto di quel giorno termina il …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_split_vacancy

`POST /api/atrion/v1/units/{id}/split_vacancy`

Modifica lo sfitto di un oggetto da un giorno: lo sfitto di quel giorno termina il giorno prima e ne inizia uno nuovo con il nuovo motivo. Solo sfitti; «locato» viene da un contratto di locazione, mai a mano.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `occupancy_split_vacancy` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `occupancy.split_vacancy` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `available_from` | date |  | Da quando l'oggetto può essere locato. |
| `date_start` | date | sì | Primo giorno del nuovo sfitto; può essere nel futuro. |
| `note` | string |  | Nota sul nuovo sfitto. |
| `planned_end` | date |  | Il nuovo sfitto è previsto fino ad allora, p. es. ristrutturazione fino al 30 giugno. |
| `vacancy_reason` | Valore: id o codice (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) | sì | Motivo del nuovo sfitto: id o codice, p. es. renovation. |
