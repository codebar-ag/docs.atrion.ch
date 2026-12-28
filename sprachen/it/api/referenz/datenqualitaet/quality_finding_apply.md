---
description: "atrion API quality_finding_apply (POST /quality_findings/{id}/apply): Accetta la proposta di un risultato il cui next_step è apply, tramite l'operazione che …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_apply

`POST /api/atrion/v1/quality_findings/{id}/apply`

Accetta la proposta di un risultato il cui next_step è apply, tramite l'operazione che userebbe una persona (per es. contact.update), e chiude il risultato. Un risultato che richiede una scelta o un lavoro manuale viene rifiutato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `quality_finding_apply` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `quality_finding.apply` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
