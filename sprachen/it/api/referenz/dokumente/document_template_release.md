---
description: "atrion API document_template_release (POST /document_templates/{id}/release): Rilascia il testo di lavoro di un modello: da ora i documenti nascono da esso."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_release

`POST /api/atrion/v1/document_templates/{id}/release`

Rilascia il testo di lavoro di un modello: da ora i documenti nascono da esso. Una versione rilasciata non cambia mai; document_template.update inizia la successiva. Rifiutato finché il testo contiene un segnaposto sconosciuto.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_template_release` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `document_template.release` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
