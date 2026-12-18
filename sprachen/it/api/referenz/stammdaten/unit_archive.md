---
description: "atrion API unit_archive (POST /units/{id}/archive): Sopprime un oggetto da un giorno con un motivo e lo archivia: la sua occupazione termina il giorno prima …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_archive

`POST /api/atrion/v1/units/{id}/archive`

Sopprime un oggetto da un giorno con un motivo e lo archivia: la sua occupazione termina il giorno prima e il suo stato è soppresso. Nulla viene eliminato. Solo atrion Administrator.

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
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date |  | Primo giorno in cui l'oggetto non esiste più, oggi o prima; per default oggi. La sua occupazione termina il giorno prima. |
| `reason` | string | sì | Perché, p. es. unito con 12/102. |
