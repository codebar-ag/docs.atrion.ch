---
description: "atrion API mandate_activate (POST /mandates/{id}/activate): Attiva un mandato in bozza dopo aver verificato i suoi dati di base (nome, indirizzo, inizio)."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_activate

`POST /api/atrion/v1/mandates/{id}/activate`

Attiva un mandato in bozza dopo aver verificato i suoi dati di base (nome, indirizzo, inizio). Restituisce tutti i dati mancanti in una volta. Solo atrion Administrator e l'importazione.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `mandate_activate` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `mandate.activate` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
