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
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date |  | Giorno del trasloco; predefinito oggi. Il vecchio indirizzo principale termina il giorno prima. |
| `street` | string | sì | Via. |
| `house_number` | string |  | Numero civico. |
| `house_number_suffix` | string |  | Complemento, per esempio a. |
| `street2` | string |  | Seconda riga dell'indirizzo. |
| `zip` | string | sì | NPA. |
| `city` | string | sì | Località. |
| `canton` | integer |  | Id del cantone (res.country.state). |
| `country` | Valore: id o codice |  | Paese: il suo id o il codice ISO 3166, p. es. CH; predefinito CH. |
| `care_of` | string |  | c/o. |
| `po_box` | string |  | Casella postale. |
