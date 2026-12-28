---
description: "atrion API property_vat_share (POST /properties/{id}/vat_share): Quota optata di un immobile in un giorno di riferimento per l'imposta precedente, per …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_vat_share

`POST /api/atrion/v1/properties/{id}/vat_share`

Quota optata di un immobile in un giorno di riferimento per l'imposta precedente, per superficie e per pigione netta. Contano i contratti in corso in quel giorno; gli oggetti sfitti non sono compresi. Quale delle due quote valga lo decide la contabilità.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `property_vat_share` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `property.vat_share` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `at` | date |  | Giorno di riferimento; predefinito oggi. |
