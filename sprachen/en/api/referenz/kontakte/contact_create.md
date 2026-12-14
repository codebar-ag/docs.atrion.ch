---
description: "atrion API contact_create (POST /contacts): Creates a contact."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_create

`POST /api/atrion/v1/contacts`

Creates a contact. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `contact_create` |
| Right | atrion User |
| Type | writing |
| Operation | `contact.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `communications` | List of object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `bank_accounts` | List of object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `allow_duplicate` | boolean |  | Create even if a possible duplicate exists (otherwise 409 possible-duplicate with the candidates). |
| `name` | string |  | Full name; for people composed from first and last name when left out. |
| `is_company` | boolean |  | True for a company, false for a person. |
| `company` | Value: id or code |  | Company this person is a contact person of. |
| `search_key` | string |  | Short name to find the contact quickly. |
| `first_name` | string |  | First name |
| `last_name` | string |  | Last name |
| `name_addition` | string |  | Extra line in the address block. |
| `nickname` | string |  | Nickname |
| `academic_title` | string |  | For example Dr. or Prof. |
| `industry` | Value: id or code |  | Industry or occupation: id or code of atrion.master.industry (Stammdaten). |
| `gender` | Value: id or code (`female`, `male`, `other`) |  | Gender |
| `date_of_birth` | date |  | Date of birth |
| `date_of_death` | date |  | Date of death |
| `nationality` | Value: id or code |  | Nationality: id or ISO 3166 code of the country, e.g. CH. |
| `place_of_origin` | string |  | Place of origin |
| `canton_of_origin` | Value: id or code |  | Canton of origin |
| `marital_status` | Value: id or code (`single`, `married`, `registered_partnership`, `divorced`, `widowed`) |  | Marital status |
| `occupation` | string |  | Job Position |
| `employer` | string |  | Employer |
| `residence_permit` | Value: id or code (`l`, `b`, `c`, `ci`, `g`) |  | Residence permit |
| `residence_permit_until` | date |  | Residence permit until |
| `legal_form` | Value: id or code (`ag`, `gmbh`, `cooperative`, `association`, `foundation`, `sole_proprietorship`, `partnership`, `public_body`, `other`) |  | Legal form |
| `business_uid` | string |  | Swiss business identification number, CHE-123.456.789. |
| `vat_number` | string |  | You can use '/' to indicate that the customer has no Tax ID. |
| `commercial_register` | string |  | Commercial register number |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |
| `notification_channel` | Value: id or code (`post`, `email`, `portal`) |  | How letters and notices reach the contact. |
| `tags` | List of Value: id or code |  | Tags |
| `note` | string |  | Notes |
| `street` | string |  | Street Name |
| `house_number` | string |  | House |
| `house_number_suffix` | string |  | For example a in 12a. |
| `street2` | string |  | Street2 |
| `zip` | string |  | Zip |
| `city` | string |  | City |
| `canton` | Value: id or code |  | State |
| `country` | Value: id or code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `care_of` | string |  | c/o |
| `po_box` | string |  | PO box |
| `address_block_manual` | boolean |  | Keep the address block as typed; it is no longer generated. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Import source |
| `import_internal_key` | string |  | Internal import key |
| `import_reference` | string |  | Import reference |
| `import_date` | date-time |  | Imported on |
