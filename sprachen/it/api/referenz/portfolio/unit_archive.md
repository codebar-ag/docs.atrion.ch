---
description: "atrion API unit_archive (POST /units/{id}/archive): Archivia un oggetto da un giorno con un motivo: la sua occupazione termina il giorno prima e il suo …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_archive

`POST /api/atrion/v1/units/{id}/archive`

Archivia un oggetto da un giorno con un motivo: la sua occupazione termina il giorno prima e il suo stato è terminato. Nulla viene eliminato. Solo atrion Administrator.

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
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore la richiesta viene eseguita di nuovo. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date |  | Primo giorno in cui l'oggetto non esiste più, oggi o prima; per default oggi. La sua occupazione termina il giorno prima. |
| `reason` | string | sì | Perché, p. es. unito con 12/102. |
| `successors` | Elenco di uuid |  | Oggetti dello stesso immobile che lo sostituiscono: l'oggetto in cui è stato unito, o gli oggetti in cui è stato suddiviso. |
