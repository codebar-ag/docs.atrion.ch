---
description: "atrion API unit_archive (POST /units/{id}/archive): Archivia un oggetto con il suo ultimo giorno e un motivo: la sua occupazione termina quel giorno e il …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_archive

`POST /api/atrion/v1/units/{id}/archive`

Archivia un oggetto con il suo ultimo giorno e un motivo: la sua occupazione termina quel giorno e il suo stato è terminato. Nulla viene eliminato. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `unit_archive` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `unit.archive` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date |  | Ultimo giorno in cui l'oggetto esiste, ieri o prima; per default ieri. La sua occupazione termina quel giorno. |
| `reason` | string | sì | Perché, p. es. unito con 12/102. |
| `successors` | Elenco di uuid |  | Oggetti dello stesso immobile che lo sostituiscono: l'oggetto in cui è stato unito, o gli oggetti in cui è stato suddiviso. |
