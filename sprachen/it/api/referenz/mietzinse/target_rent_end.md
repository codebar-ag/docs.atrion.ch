---
description: "atrion API target_rent_end (POST /target_rents/{id}/end): Termina una pigione teorica senza crearne una nuova, per es. quando il proprietario usa lui stesso …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_end

`POST /api/atrion/v1/target_rents/{id}/end`

Termina una pigione teorica senza crearne una nuova, per es. quando il proprietario usa lui stesso l'oggetto. Una nuova pigione teorica termina da sola quella aperta (target_rent.create).

| Proprietà | Valore |
|---|---|
| Strumento MCP | `target_rent_end` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `target_rent.end` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date | sì | Ultimo giorno della pigione teorica. |
