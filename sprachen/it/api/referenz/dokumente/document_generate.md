---
description: "atrion API document_generate (POST /op/document.generate): Genera un documento da un modello rilasciato e lo archivia subito come PDF/A, con il riferimento …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_generate

`POST /api/atrion/v1/op/document.generate`

Genera un documento da un modello rilasciato e lo archivia subito come PDF/A, con il riferimento sulla pagina, il suo tipo e i record a cui appartiene. Rifiutato finché un segnaposto non ha un valore; document_template.preview con released lo mostra prima. In seguito non cambia mai.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_generate` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `document.generate` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `template` | uuid | sì | Modello rilasciato; valgono il suo tipo di documento e il suo layout. |
| `record` | string | sì | Id del record per cui viene creato: secondo il modello un mandato, un immobile, un oggetto, un contratto o una parte. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Predefinita: la lingua della parte, del conduttore o del mandato. |
| `date` | date |  | Data del documento; predefinita oggi. |
| `mandate` | uuid |  | Mandato a cui appartiene il documento di una parte e di cui porta la carta intestata; obbligatorio per una parte. |
