---
description: "atrion API lease_guarantee_correct (POST /lease_guarantees/{id}/correct): Corregge importo, date, motivo della fine o nota di una fideiussione registrata in …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_correct

`POST /api/atrion/v1/lease_guarantees/{id}/correct`

Corregge importo, date, motivo della fine o nota di una fideiussione registrata in modo errato, con una nota obbligatoria. Per un altro fideiussore terminare questa e crearne una nuova.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_guarantee_correct` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease_guarantee.correct` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `amount` | number |  | Importo corretto in CHF; 0 se non è concordato alcun importo. |
| `correction_note` | string | sì | Perché viene corretto. |
| `date_end` | date o null |  | Ultimo giorno corretto; null lo riapre. |
| `date_start` | date |  | Primo giorno corretto. |
| `end_reason` | Valore: id o codice (`agreed`, `lease_ended`, `replaced`, `released`, `death`, `other`) o null |  | Motivo della fine corretto. |
| `note` | string o null |  | Nota corretta; null la rimuove. |
