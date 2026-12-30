---
description: "atrion API contact_move (POST /contacts/{id}/move): Trasferisce un contatto a un nuovo indirizzo principale a partire da una data."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_move

`POST /api/atrion/v1/contacts/{id}/move`

Trasferisce un contatto a un nuovo indirizzo principale a partire da una data. Il vecchio indirizzo principale resta come indirizzo terminato; così la cronologia è conservata.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `contact_move` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `contact.move` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `canton` | Valore: id o codice |  | Cantone: il suo id o la sua sigla, per es. ZH. |
| `care_of` | string |  | c/o. |
| `city` | string | sì | Località. |
| `country` | Valore: id o codice |  | Paese: il suo id o il codice ISO 3166, p. es. CH; predefinito CH. |
| `date` | date |  | Giorno del trasloco; predefinito oggi. Il vecchio indirizzo principale termina il giorno prima. |
| `house_number` | string |  | Numero civico. |
| `house_number_suffix` | string |  | Complemento, per esempio a. |
| `po_box` | string |  | Numero della casella postale. |
| `po_box_only` | boolean |  | True per una casella postale senza numero: nella lettera c'è solo «Casella postale». Con un numero in po_box conta quello. |
| `street` | string |  | Via; può mancare solo con una casella postale. |
| `street2` | string |  | Seconda riga dell'indirizzo. |
| `zip` | string | sì | NPA. 4 cifre in Svizzera e nel Liechtenstein, altrove al massimo 10 lettere e cifre, senza contare spazi e trattini. |
