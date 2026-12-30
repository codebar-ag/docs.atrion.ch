---
description: "atrion API kai_sources (POST /op/kai.sources): Elenca le fonti nelle conoscenze di Kai con tipo, titolo, numero, origine, data e stato, le più recenti per …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_sources

`POST /api/atrion/v1/op/kai.sources`

Elenca le fonti nelle conoscenze di Kai con tipo, titolo, numero, origine, data e stato, le più recenti per prime, e quante ce ne sono per categoria, tema, tipo, origine, stato e anno.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `kai_sources` |
| Diritto | atrion_kai.group_kai |
| Tipo | lettura |
| Operazione | `kai.sources` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `art` | string |  | Solo le fonti di questo tipo, ad es. Gesetz: il suo codice in filters.arts. |
| `descending` | boolean |  | Con sort: in ordine inverso. |
| `historical` | boolean |  | Anche ciò che non vale più; false lo esclude, salvo se status lo richiede. |
| `kind` | string |  | Solo fonti di questo tipo: il suo codice da kinds. |
| `limit` | integer |  | Numero massimo di fonti. |
| `offset` | integer |  | Numero di fonti da saltare. |
| `origin` | string: `CH`, `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` |  | Solo le fonti della Confederazione (CH) o di questo cantone. |
| `sort` | string: `art`, `title`, `number`, `origin`, `date`, `status` |  | Ordinare secondo questo; se omesso, le più recenti per prime. Ciò che non lo ha viene per ultimo. |
| `status` | string: `current`, `partly_outdated`, `past`, `future`, `unchecked` |  | Solo le fonti con questo stato. |
| `text` | string |  | Parole del titolo, del numero, dell'origine, della data, del tema o dell'autore. |
| `topic` | string |  | Solo fonti di questo tema: il suo codice da topics. |
| `year` | integer |  | Solo le fonti la cui data è in questo anno. |
