---
description: "atrion API relation_correct (POST /relations/{id}/correct): Corregge a posteriori il tipo o le date di una relazione, con una nota obbligatoria."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_correct

`POST /api/atrion/v1/relations/{id}/correct`

Corregge a posteriori il tipo o le date di una relazione, con una nota obbligatoria. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `relation_correct` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `relation.correct` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `relation_type` | Valore: id o codice (`deputy`, `guardian`, `parents`, `attorney`, `executor`, `spouse`, `registered_partner`, `life_partner`) |  | Tipo corretto: id o codice di atrion.master.relation.type. |
| `date_start` | date |  | Inizio corretto. |
| `date_end` | date o null |  | Fine corretta; null la fa decorrere di nuovo. |
| `end_reason` | Valore: id o codice (`lifted`, `revoked`, `death`, `separation`, `other`) o null |  | Motivo della fine corretto. |
| `correction_note` | string | sì | Perché i dati vengono corretti. |
