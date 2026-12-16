---
description: "atrion API address_create (POST /addresses): Crea un indirizzo."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_create

`POST /api/atrion/v1/addresses`

Crea un indirizzo. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `address_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `address.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `address_block_manual` | boolean |  | Mantenere il blocco indirizzo come inserito; non viene più generato. |
| `canton` | Valore: id o codice |  | Stato |
| `care_of` | string |  | c/o |
| `city` | string |  | Località |
| `contact` | Valore: id o codice | sì | Contatto o contatto d'indirizzo della parte a cui appartiene l'indirizzo. |
| `country` | Valore: id o codice |  | Paese: il suo id o il codice ISO 3166, p. es. CH; predefinito CH. |
| `date_end` | date |  | Valido fino al |
| `date_start` | date |  | Valido dal |
| `house_number` | string |  | Civico |
| `house_number_suffix` | string |  | Per esempio a in 12a. |
| `import_date` | date-time |  | Importato il |
| `import_internal_key` | string |  | Chiave d'importazione interna |
| `import_reference` | string |  | Numero precedente |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Fonte d'importazione |
| `name` | string |  | Nome del destinatario se diverso. |
| `po_box` | string |  | Numero della casella postale. |
| `reported_date` | date |  | Quando è stato comunicato il cambiamento d'indirizzo. |
| `street` | string |  | Nome via |
| `street2` | string |  | Indirizzo 2 |
| `type` | Valore: id o codice (`correspondence`, `invoice`, `delivery`, `payout`, `other`) | sì | Salvato nel campo tipo di Odoo, che Odoo usa per gli indirizzi di fatturazione e di consegna. |
| `zip` | string |  | NPA |
