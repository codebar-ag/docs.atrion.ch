---
description: "atrion API kai_configuration (POST /op/kai.configuration): Mostra la configurazione di Kai: il modello, chi può fare domande, quale diritto vale, che cosa …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_configuration

`POST /api/atrion/v1/op/kai.configuration`

Mostra la configurazione di Kai: il modello, chi può fare domande, quale diritto vale, che cosa Kai può leggere e lo stato del file delle conoscenze. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `kai_configuration` |
| Diritto | atrion Administrator |
| Tipo | lettura |
| Operazione | `kai.configuration` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
