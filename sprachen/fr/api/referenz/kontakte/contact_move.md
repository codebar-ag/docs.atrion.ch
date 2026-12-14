---
description: "atrion API contact_move (POST /contacts/{id}/move): Moves a contact to a new main address from a date on."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_move

`POST /api/atrion/v1/contacts/{id}/move`

Moves a contact to a new main address from a date on. The old main address stays as an ended address, so the history is kept.

| Propriété | Valeur |
|---|---|
| Outil MCP | `contact_move` |
| Droit | atrion User |
| Type | écriture |
| Opération | `contact.move` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id of the record. |
| `Idempotency-Key` | en-tête |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | en-tête |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date |  | Day of the move; default today. The old main address ends the day before. |
| `street` | string | oui | Street. |
| `house_number` | string |  | House number. |
| `house_number_suffix` | string |  | Suffix, for example a. |
| `street2` | string |  | Second address line. |
| `zip` | string | oui | Postcode. |
| `city` | string | oui | Place. |
| `canton` | integer |  | Id of the canton (res.country.state). |
| `country` | Valeur : id ou code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `care_of` | string |  | c/o. |
| `po_box` | string |  | PO box. |
