---
description: "atrion API document_template_preview (POST /document_templates/{id}/preview): Riempie il testo di lavoro di un modello, anche di una bozza, o la sua …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_preview

`POST /api/atrion/v1/document_templates/{id}/preview`

Riempie il testo di lavoro di un modello, anche di una bozza, o la sua versione rilasciata con un record e restituisce il PDF. Non salva nulla; document.generate crea e archivia un documento.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_template_preview` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `document_template.preview` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date |  | Data del documento, predefinito oggi: indica il locatore di quel giorno. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Predefinita: la lingua della parte, del conduttore o del mandato. |
| `mandate` | uuid |  | Mandato di cui porta la carta intestata; necessario solo per un modello per una parte. |
| `record` | uuid | sì | Id del record con cui viene compilato: secondo il modello un mandato, un immobile, un oggetto, un contratto o una parte. |
| `released` | boolean |  | True: la versione rilasciata invece del testo di lavoro. |
