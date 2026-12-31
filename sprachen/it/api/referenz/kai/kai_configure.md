---
description: "atrion API kai_configure (POST /op/kai.configure): Modifica la configurazione di Kai."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_configure

`POST /api/atrion/v1/op/kai.configure`

Modifica la configurazione di Kai. Ciò che manca resta com'è. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `kai_configure` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `kai.configure` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `access` | string: `user`, `admin` |  | Chi può fare domande. |
| `accounting` | boolean |  | Kai legge fatture, pagamenti, partite aperte e saldi. |
| `canton` | string: `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` o null |  | Le regole cantonali che valgono allora; null: tutto il Paese. |
| `country` | string: `CH` |  | Il diritto che vale quando una domanda non riguarda alcun immobile. Un Cantone di un altro Paese viene tolto. |
| `documents` | boolean |  | Kai trova e legge documenti. |
| `inbox` | boolean |  | Kai legge la posta in arrivo e i messaggi sui record. |
| `mcp` | boolean |  | Kai risponde anche tramite MCP. |
| `model` | string |  | Il modello di chat con cui Kai risponde, di un provider raggiungibile e autorizzato a ricevere dati personali. |
| `provider` | uuid |  | Provider del modello; necessario solo se più provider offrono un modello con questo nome. |
| `records` | boolean |  | Kai consulta i dati di atrion con i diritti della persona che chiede. |
| `sorting` | boolean |  | Il modello ordina i passaggi trovati; una chiamata in più al provider per ogni domanda. |
| `web` | boolean |  | Kai cerca in internet quando le sue conoscenze non bastano. |
