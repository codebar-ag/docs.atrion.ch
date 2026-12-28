---
description: "atrion API management_unit_update (PATCH /management_units/{id}): Modifica campi dell'amministrazione."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_update

`PATCH /api/atrion/v1/management_units/{id}`

Modifica campi dell'amministrazione. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `management_unit_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `management_unit.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `address_contact` | Valore: id o codice |  | Indirizzo e mittente delle lettere di questa amministrazione. |
| `code` | string |  | Chiave tecnica fissa; senza di essa l'amministrazione riceve il prossimo numero libero (valore iniziale nelle impostazioni). |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `letterhead_color` | string |  | Colore del nome e dei titoli, per es. #0B1F3A. |
| `letterhead_font` | string: `outfit`, `open_sans`, `roboto` |  | Carattere |
| `letterhead_footer` | string |  | In fondo a ogni pagina; la riga del mittente se il campo è vuoto. |
| `letterhead_line_color` | string |  | Colore delle linee nelle tabelle e sopra il piè di pagina, per es. #C3CFDB. |
| `letterhead_logo` | string |  | Il file immagine (PNG, JPEG o SVG) in base64; null rimuove il logo. |
| `letterhead_place` | string |  | Davanti alla data; la località dell'amministrazione se il campo è vuoto. |
| `letterhead_sender` | string |  | Le righe in alto a destra dei documenti; l'indirizzo dell'amministrazione se il campo è vuoto. |
| `letterhead_sender_line` | string |  | Una riga sopra il destinatario nella finestra dell'indirizzo; nome e indirizzo dell'amministrazione se il campo è vuoto. |
| `letterhead_window` | string: `right`, `left` |  | Lato della finestra delle buste; SN 010130 ammette entrambi. |
| `name` | string |  | Nome |
| `sequence` | integer |  | Sequenza |
| `teams` | Elenco di Valore: id o codice |  | I team che lavorano per questa amministrazione; i loro membri ne vedono i mandati. |
