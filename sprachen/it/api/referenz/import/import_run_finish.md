---
description: "atrion API import_run_finish (POST /import_runs/{id}/finish): Conclude un'esecuzione di importazione in corso e salva il suo rapporto: conteggi per tipo di …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_finish

`POST /api/atrion/v1/import_runs/{id}/finish`

Conclude un'esecuzione di importazione in corso e salva il suo rapporto: conteggi per tipo di dati, nessun dato personale. Solo l'utente che ha avviato l'esecuzione o atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `import_run_finish` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `import_run.finish` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `report` | oggetto | sì | Solo conteggi, per tipo di dati: {"contact": {"source": 1916, "created": 1900, "skipped": 10, "refused": 6}}. Nomi in snake_case, numeri almeno 0; mai valori di record. Significato fisso: source (record nel vecchio sistema), created, updated, skipped (tralasciati di proposito), refused (rifiutati da atrion), merged; altri sono ammessi. |
