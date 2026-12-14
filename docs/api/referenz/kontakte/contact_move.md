---
description: "atrion API contact_move (POST /contacts/{id}/move): Moves a contact to a new main address from a date on."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_move

`POST /api/atrion/v1/contacts/{id}/move`

Moves a contact to a new main address from a date on. The old main address stays as an ended address, so the history is kept.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_move` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `contact.move` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date |  | Day of the move; default today. The old main address ends the day before. |
| `street` | string | ja | Street. |
| `house_number` | string |  | House number. |
| `house_number_suffix` | string |  | Suffix, for example a. |
| `street2` | string |  | Second address line. |
| `zip` | string | ja | Postcode. |
| `city` | string | ja | Place. |
| `canton` | integer |  | Id of the canton (res.country.state). |
| `country` | Wert: Id oder Code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `care_of` | string |  | c/o. |
| `po_box` | string |  | PO box. |
