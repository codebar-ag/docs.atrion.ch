---
description: "atrion API party_find_duplicates (POST /op/party.find_duplicates): Finds possible duplicates before creating: contacts by normalised name with postcode, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_find_duplicates

`POST /api/atrion/v1/op/party.find_duplicates`

Finds possible duplicates before creating: contacts by normalised name with postcode, date of birth or UID, and communities with the same members.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `party_find_duplicates` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `party.find_duplicates` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `name` | string |  | Name of a person or company. |
| `zip` | string |  | Postcode, narrows the name match. |
| `date_of_birth` | date |  | Date of birth, narrows the name match. |
| `business_uid` | string |  | UID, narrows the name match. |
| `member_ids` | Elenco di integer |  | Contact ids: finds communities with exactly these current members. |
