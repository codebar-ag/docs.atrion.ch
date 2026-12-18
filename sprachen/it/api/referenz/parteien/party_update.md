---
description: "atrion API party_update (PATCH /parties/{id}): Modifica campi della parte."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_update

`PATCH /api/atrion/v1/parties/{id}`

Modifica campi della parte. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `party_update` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `party.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `bank_accounts` | Elenco di object |  | L'elenco completo: le voci con id vengono modificate, quelle senza id aggiunte, quelle mancanti archiviate. |
| `canton` | Valore: id o codice |  | Stato |
| `care_of` | string |  | c/o |
| `city` | string |  | Località |
| `communications` | Elenco di object |  | L'elenco completo: le voci con id vengono modificate, quelle senza id aggiunte, quelle mancanti archiviate. |
| `country` | Valore: id o codice |  | Paese: il suo id o il codice ISO 3166, p. es. CH; predefinito CH. |
| `decedent` | Valore: id o codice |  | Per una comunione ereditaria: la persona defunta (contatto); la comunione prende il suo nome. |
| `house_number` | string |  | Civico |
| `house_number_suffix` | string |  | Per esempio a in 12a. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Lingua di corrispondenza. |
| `notification_channel` | Valore: id o codice (`post`, `email`, `portal`) |  | Come lettere e comunicazioni raggiungono il contatto. |
| `po_box` | string |  | Numero della casella postale. |
| `street` | string |  | Nome via |
| `street2` | string |  | Indirizzo 2 |
| `subtype` | Valore: id o codice (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Tipo di comunione: id o codice di atrion.master.community.type; solo per il tipo comunione. |
| `zip` | string |  | NPA |
