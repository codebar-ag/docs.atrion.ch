---
description: "atrion API unit_create_many (POST /op/unit.create_many): Crea fino a 500 oggetti in una volta, tutti o nessuno, p. es. un nuovo edificio con i suoi …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_create_many

`POST /api/atrion/v1/op/unit.create_many`

Crea fino a 500 oggetti in una volta, tutti o nessuno, p. es. un nuovo edificio con i suoi appartamenti e posteggi. I numeri omessi proseguono per immobile.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `unit_create_many` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `unit.create_many` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `units` | Elenco di object | sì | Fino a 500 oggetti, ciascuno come per unit.create. |
