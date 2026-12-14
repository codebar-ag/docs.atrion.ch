---
description: "atrion API party_update (PATCH /parties/{id}): Changes fields of a party."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_update

`PATCH /api/atrion/v1/parties/{id}`

Changes fields of a party. Fields left out stay as they are.

| Propriété | Valeur |
|---|---|
| Outil MCP | `party_update` |
| Droit | atrion User |
| Type | écriture |
| Opération | `party.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id of the record. |
| `Idempotency-Key` | en-tête |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | en-tête |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | requête |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `communications` | Liste de object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `bank_accounts` | Liste de object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `name` | string |  | Name; for a community composed from the members when left out. |
| `subtype` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `other`) |  | Kind of community: id or code of atrion.master.community.type; only for type community. |
| `notification_channel` | Valeur : id ou code (`post`, `email`, `portal`) |  | How letters and notices reach the contact. |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |
| `street` | string |  | Street Name |
| `house_number` | string |  | House |
| `house_number_suffix` | string |  | For example a in 12a. |
| `street2` | string |  | Street2 |
| `zip` | string |  | Zip |
| `city` | string |  | City |
| `canton` | Valeur : id ou code |  | State |
| `country` | Valeur : id ou code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `care_of` | string |  | c/o |
| `po_box` | string |  | PO box |
