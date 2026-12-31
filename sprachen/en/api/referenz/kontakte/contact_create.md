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
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `academic_title` | string |  | For example Dr. or Prof. |
| `address_block_manual` | boolean |  | Keep the address block as typed; it is no longer generated. |
| `allow_duplicate` | boolean |  | Create even if a possible duplicate exists (otherwise 409 possible-duplicate with the candidates). |
| `bank_accounts` | List of object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `business_uid` | string |  | Swiss enterprise identification number, CHE-123.456.789. Kept in the identifier CH_EN. |
| `canton` | Value: id or code |  | State |
| `canton_of_origin` | Value: id or code |  | Canton of origin |
| `care_of` | string |  | c/o |
| `city` | string |  | City |
| `commercial_register` | string |  | For example CH-020.3.012.345-6. |
| `communications` | List of object |  | The complete list: entries with id change, without id are added, missing ones archived. |
| `company` | Value: id or code |  | Company this person is a contact person of. |
| `country` | Value: id or code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `date_of_birth` | date |  | Date of birth |
| `date_of_death` | date |  | Date of death |
| `email` | string |  | Main email address, stored in lower case; further ones in communications. |
| `employer` | string |  | Employer |
| `first_name` | string |  | First name |
| `gender` | Value: id or code (`male`, `female`, `other`) |  | Gender |
| `house_number` | string |  | House |
| `house_number_suffix` | string |  | For example a in 12a. |
| `import_internal_key` | string |  | Internal import key |
| `import_reference` | string |  | Import reference |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Import source |
| `industry` | Value: id or code |  | Industry or occupation: id or code of res.partner.industry (Stammdaten). |
| `is_company` | boolean |  | True for a company, false for a person. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Correspondence language. |
| `last_name` | string |  | Last name |
| `legal_form` | Value: id or code (`sole_proprietorship`, `partnership`, `limited_partnership`, `partnership_limited_by_shares`, `ag`, `gmbh`, `cooperative`, `association`, `foundation`, `foreign_branch`, `special_form`, `collective_investment_partnership`, `sicav`, `sicaf`, `public_institution`, `non_commercial_procuration`, `family_community_head`, `swiss_branch`, `federal_administration`, `cantonal_administration`, `district_administration`, `municipal_administration`, `public_body`, `federal_enterprise`, `cantonal_enterprise`, `district_enterprise`, `municipal_enterprise`, `public_corporation_enterprise`, `simple_partnership`, `foreign_branch_unregistered`, `foreign_public_enterprise`, `foreign_public_administration`, `international_organisation`, `other_cooperative`, `trust`, `fund`, `foreign_enterprise`, `other`) |  | Legal form |
| `marital_status` | Value: id or code (`single`, `married`, `widowed`, `divorced`, `unmarried`, `registered_partnership`, `dissolved_partnership`, `unknown`) |  | Marital status |
| `name` | string |  | Full name; for people composed from first and last name when left out. |
| `name_addition` | string |  | Extra line in the address block. |
| `nationality` | Value: id or code |  | Nationality: id or ISO 3166 code of the country, e.g. CH. |
| `nickname` | string |  | Name the person goes by (eCH-0011 callName). |
| `note` | string |  | Notes |
| `notification_channel` | Value: id or code (`post`, `email`, `portal`) |  | How letters and notices reach the contact. |
| `occupation` | string |  | Job Position |
| `phone` | string |  | Main phone number, stored as E.164 (by the country of the contact); further ones in communications. |
| `place_of_origin` | string |  | Of Swiss citizens; several separated by commas, the canton of origin belongs to the first. |
| `po_box` | string |  | Number of the PO box. |
| `po_box_only` | boolean |  | True for a PO box without a number: the letter says only «PO box». With a number in po_box that one counts. |
| `residence_permit` | Value: id or code (`b`, `c`, `ci`, `f`, `g`, `l`, `n`, `s`, `notifiable`, `diplomat`, `international_official`, `unassigned`) |  | Residence permit |
| `residence_permit_agreement` | string: `eu_efta`, `other` |  | Subcategory of eCH-0006; empty when not known. |
| `residence_permit_until` | date |  | Residence permit until |
| `search_key` | string |  | Short name to find the contact quickly. |
| `street` | string |  | Street Name |
| `street2` | string |  | Street2 |
| `tags` | List of Value: id or code |  | Tags |
| `vat_number` | string |  | You can use '/' to indicate that the customer has no Tax ID. |
| `website` | string |  | Main website; further ones in communications. |
| `zip` | string |  | Postcode. 4 digits in Switzerland and Liechtenstein, elsewhere at most 10 letters and digits besides spaces and hyphens. |
