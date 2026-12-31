---
description: "The atrion data model: mandates, portfolio, leases, parties, master data and interface with all fields, generated from the code."
---

<!-- Erzeugt von scripts/gen_datenmodell.py aus docs/entwickler/datenmodell.json, bitte nicht von Hand ändern. -->

# Data model

The models atrion adds to Odoo, with all their own fields. Fields of Odoo itself are not listed here. How atrion builds on Odoo is described under [atrion and Odoo](aufbau.md).

## Overview

The most important references (`many2one`). Mandate is `atrion.mandate`, party `atrion.party`, membership `atrion.party.membership`, contact `res.partner`, company `res.company`, management unit `atrion.management.unit`. The legal owner of a mandate is always a party.

```mermaid
erDiagram
    Mandate }o--|| Company : "own company"
    Mandate }o--|| ManagementUnit : "management unit"
    Mandate }o--o| Party : "legal owner"
    Party }o--|| Contact : "address"
    Membership }o--|| Party : "party"
    Membership }o--|| Contact : "member"
    Communication }o--|| Contact : "contact"
    ManagementUnit }o--|| Company : "management company"
    Property }o--|| Mandate : "mandate"
    Building }o--|| Property : "property"
    Unit }o--|| Property : "property"
    Unit }o--o| Building : "building"
    Lease }o--|| Unit : "unit"
    Lease }o--o| Lease : "main lease"
    Tenancy }o--|| Lease : "lease"
    Tenancy }o--|| Party : "party"
    Rent }o--|| Lease : "lease"
    Deposit }o--|| Lease : "lease"
    Termination }o--|| Lease : "lease"
    PrivacyRequest }o--|| Contact : "person"
```

**Import keys.** Every business model inherits `atrion.import.mixin` with `import_source`, `import_internal_key` and `import_reference`. On `res.partner` and `res.partner.bank` they are called `atrion_import_…`. The tables below leave them out.

## Mandates

A mandate is a managed property. Every mandate has its own Odoo company (`res.company`) for accounting.

### atrion.mandate

atrion: mandate. Module `atrion_accounting, atrion_api, atrion_base, atrion_contracts, atrion_documents, atrion_mandates, atrion_properties, atrion_quality, atrion_receivables`, inherits `atrion.chosen.mandates.mixin`, `atrion.contract.rent.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `atrion.team.link.mixin`, `mail.activity.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `atrion_document_count` | integer |  | Number of documents *(computed)* |
| `atrion_documents_folder_id` | → `documents.document` |  | Folder of the documents |
| `atrion_map_sight` | selection |  | Right *(computed)* |
| `atrion_map_user_id` | → `res.users` |  | User *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `bank_account_ids` | ⇄ `res.partner.bank` |  | Bank accounts: The accounts in use of the company of the mandate. *(computed)* |
| `building_count` | integer |  | Number of buildings *(computed)* |
| `company_id` | → `res.company` | yes | Company |
| `contract_rent` | monetary |  | Contract rent per month: Gross rent per month of the leases that run today. *(computed)* |
| `contract_rent_currency_id` | → `res.currency` |  | Currency of the contract rent *(computed)* |
| `date_end` | date |  | End of management |
| `date_start` | date | yes | Start of management |
| `fiscal_year_end_month` | selection |  | Financial year ends in: Month whose last day closes the financial year of the mandate; December unless something else is agreed. *(computed)* |
| `lang` | selection | yes | Language |
| `lease_count` | integer |  | Number of leases *(computed)* |
| `legal_owner_contact_pick_id` | → `res.partner` |  | Or choose a contact: A person or company: atrion uses its party, or creates it when saving. *(computed)* |
| `legal_owner_membership_ids` | ⇇ `atrion.party.membership` |  | Members of the party *(computed)* |
| `legal_owner_partner_id` | → `res.partner` |  | Owner address: The address contact of the party; it is the address of the company. |
| `legal_owner_party_id` | → `atrion.party` |  | Legal owner: Always a party: a person, a company or a community. A contact chosen as owner gets its own party. |
| `management_company_id` | → `res.company` | yes | Managed by |
| `management_scope_id` | → `atrion.master.management.scope` | yes | Kind of management |
| `management_unit_id` | → `atrion.management.unit` | yes | Management unit |
| `mandate_type_id` | → `atrion.master.mandate.type` | yes | Mandate type |
| `number` | char | yes | Number |
| `opened_at` | datetime |  | Opened at |
| `opened_by_id` | → `res.users` |  | Opened by |
| `opened_channel` | selection |  | Opened through |
| `property_count` | integer |  | Number of properties *(computed)* |
| `property_ids` | ⇇ `atrion.property` |  | Properties |
| `retention_years` | integer | yes | Retention (years): At least 10 years (Swiss Code of Obligations, art. 958f). |
| `state` | selection | yes | Status |
| `team_ids` | ⇄ `atrion.team` |  | Teams: The teams that look after this mandate, beside those of its management unit. |
| `termination_date` | date |  | Terminated on |
| `termination_reason_id` | → `atrion.master.termination.reason` |  | Termination reason |
| `unit_count` | integer |  | Number of units *(computed)* |
| `vacancy_count` | integer |  | Vacant units: Units vacant today for a reason that counts in the vacancy rate. *(computed)* |
| `vat_liable` | boolean |  | Liable for VAT: The bookkeeping of the mandate is registered for VAT, with the VAT number of the mandate company. |
| `vat_liable_start` | date |  | Liable for VAT from |
| `vat_option` | boolean |  | Opted for VAT: Default for new properties of the mandate: opted for VAT from the start of their management. The option itself is kept per property (#129). |
| `vat_period` | selection | yes | VAT period: How often a mandate liable for VAT hands in its VAT return. |


## Parties and memberships

A party is a person, a company or a community (such as a community of heirs). Its members are contacts with role, share and period.

### atrion.party

atrion: party. Module `atrion_contracts, atrion_documents, atrion_mandates, atrion_parties, atrion_properties`, inherits `atrion.archive.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_document_count` | integer |  | Number of documents *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `community_default_role_id` | → `atrion.master.membership.role` |  | Default role of the members: Role a new member gets unless another is given. *(computed)* |
| `community_name_rule` | selection |  | Name rule: How atrion forms the name of a community of this kind from its current members. *(computed)* |
| `community_type_id` | → `atrion.master.community.type` |  | Kind of community |
| `contact_count` | integer |  | Number of contacts: The address contact and today's members. *(computed)* |
| `decedent_id` | → `res.partner` |  | Deceased person: For a community of heirs: the person who left the estate. The community is named after this person. |
| `has_shares` | boolean |  | Members have shares: Only a community whose kind knows shares has them; a person, a company and a kind without shares show no share column. *(computed)* |
| `lease_count` | integer |  | Number of leases *(computed)* |
| `mandate_count` | integer |  | Number of mandates: Mandates whose legal owner the party is. *(computed)* |
| `member_ids` | ⇄ `res.partner` |  | Current members *(computed)* |
| `members_source` | char |  | Members follow from: Where the members come from when they are not kept by hand. *(computed)* |
| `membership_ids` | ⇇ `atrion.party.membership` |  | Memberships |
| `name_manual` | boolean |  | Name given by hand: The community has a name of its own, which stays when its members or addresses change. Without one the name is formed from them. |
| `number` | char |  | Number: Given from the sequence atrion.party.number when the party is created. |
| `ownership_ids` | ⇇ `atrion.property.ownership` |  | Ownership |
| `partner_id` | → `res.partner` | yes | Address: Letters and invoices go to this contact. For a person or company it is the contact itself. |
| `party_letter_salutation` | char |  | Party letter salutation *(computed)* |
| `party_salutation` | char |  | Party salutation *(computed)* |
| `party_type_code` | char |  | Type code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(computed)* |
| `party_type_id` | → `atrion.master.party.type` | yes | Type |
| `property_count` | integer |  | Number of properties: Properties the party owns today. *(computed)* |
| `share_bar` | html |  | Shares of the members *(computed)* |
| `unit_ownership_ids` | ⇇ `atrion.unit.ownership` |  | Owned units |


### atrion.party.membership

atrion: party membership. Module `atrion_parties`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.share.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `contact_id` | → `res.partner` | yes | Member |
| `correction_note` | text |  | Correction note |
| `date_end` | date |  | Member until: Last day it holds; empty while it is open. |
| `date_start` | date |  | Member from: Empty when nobody knows since when. |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | End reason |
| `is_current` | boolean |  | Current: Holds today. *(computed)* |
| `is_single` | boolean |  | Only member: The party is a person or company: it has one member at a time. |
| `party_has_shares` | boolean |  | Party has shares: Only a community whose kind knows shares has them; a person, a company and a kind without shares show no share column. *(computed)* |
| `party_id` | → `atrion.party` | yes | Party |
| `role_id` | → `atrion.master.membership.role` | yes | Role |
| `role_label` | char |  | Role of the member: The role by the gender of the member: Eigentümerin, Eigentümer, else neutral. *(computed)* |
| `share` | char |  | Share: A fraction as in the land register, for example 1/3 or 50/1000; 1/1 is the whole. |
| `share_percent` | float |  | Share (%): The share in percent, rounded. Calculated from the fraction. |


## Contacts

Contacts are Odoo's `res.partner`. atrion adds fields with the prefix `atrion_` and keeps communication channels in a model of its own.

### res.partner

Odoo model. Only the fields atrion and its modules add or change are listed here.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_address_company_id` | → `res.partner` |  | Company of the address shown *(computed)* |
| `atrion_anonymised_on` | datetime |  | Anonymised on: The personal data of this contact were erased for good. |
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `atrion_communication_ids` | ⇇ `atrion.communication` |  | Further communication: Phone numbers, email addresses and websites beyond the main ones of the contact. |
| `atrion_contact_person_ids` | ⇇ `res.partner` |  | Contact persons: Persons who work for this company (#248). |
| `atrion_dispute_note` | text |  | Disputed data: What the person disputes and nobody can verify, or what must be kept; it goes with the data wherever they are shown (dispute note, art. 32 par. 3 FADP). |
| `atrion_duplicate_hint` | char |  | Possible duplicates: Contacts of the same name that atrion knows already, shown while a new contact is entered. *(computed)* |
| `atrion_has_mandate` | boolean |  | Belongs to a mandate: Legal owner of a mandate, owner of one of its properties or units, tenant or guarantor of a lease, or member of such a party. *(computed)* |
| `atrion_is_party_address` | boolean |  | Address of a community: The address contact of a community party; it is never a member itself. |
| `atrion_lease_count` | integer |  | Leases of the contact: Leases of the parties the contact is or was a member of. *(computed)* |
| `atrion_managed` | boolean |  | atrion contact: Set by atrion when it uses this contact. atrion screens, REST and MCP show only these. |
| `atrion_membership_ids` | ⇇ `atrion.party.membership` |  | Party memberships |
| `atrion_merged_ids` | ⇇ `atrion.merged.contact` |  | Merged contacts: Duplicates merged into this contact, with their import keys. |
| `atrion_name_key` | char |  | Name for duplicate search |
| `atrion_notification_channel_id` | → `atrion.master.notification.channel` |  | Notification channel: How letters and notices reach the contact. |
| `atrion_party_count` | integer |  | Number of parties: Parties the contact is a member of today or whose address it is. *(computed)* |
| `atrion_party_id` | → `atrion.party` |  | Party of this address *(computed)* |
| `atrion_phone_formatted` | char |  | Phone to read *(computed)* |
| `atrion_property_count` | integer |  | Number of properties of its parties: Properties its parties own today. *(computed)* |
| `atrion_relation_badge` | char |  | Relation badge: E.g. «under deputyship» while a deputyship runs. *(computed)* |
| `atrion_relation_ids` | ⇄ `atrion.contact.relation` |  | Relations: Relations of the contact in both directions, current and ended. *(computed)* |
| `atrion_search_key` | char |  | Search key: Short name to find the contact quickly. |
| `atrion_self_id` | → `res.partner` |  | Contact name: The contact itself, so a list can show its name as a link. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_type` | selection |  | Company Type: Switch between a person and a company; the same as "Is a Company". *(computed)* |
| `industry_id` | → `res.partner.industry` |  | Industry or occupation: Industry of a company or occupation of a person; maintained in Stammdaten. |
| `is_company` | boolean |  | Is a Company: Check if the contact is a company, otherwise it is a person |
| `l10n_ch_academic_title` | char |  | Academic title: For example Dr. or Prof. |
| `l10n_ch_address_block` | text |  | Address block: Recipient block by the rules of Swiss Post. |
| `l10n_ch_address_block_manual` | boolean |  | Address block by hand: Keep the address block as typed; it is no longer generated. |
| `l10n_ch_address_block_warning` | char |  | Address block warning *(computed)* |
| `l10n_ch_address_type_id` | → `l10n_ch.address.type` |  | Address type: Kept in Odoo's own field type, which Odoo uses for invoice and delivery addresses. *(computed)* |
| `l10n_ch_bfs_number` | integer |  | BFS number *(computed)* |
| `l10n_ch_call_name` | char |  | Call name: Name the person goes by (eCH-0011 callName). |
| `l10n_ch_canton_of_origin_id` | → `res.country.state` |  | Canton of origin |
| `l10n_ch_care_of` | char |  | c/o |
| `l10n_ch_commercial_register` | char |  | Commercial register number: For example CH-020.3.012.345-6. |
| `l10n_ch_date_end` | date |  | Valid until |
| `l10n_ch_date_of_birth` | date |  | Date of birth |
| `l10n_ch_date_of_death` | date |  | Date of death |
| `l10n_ch_date_start` | date |  | Valid from |
| `l10n_ch_employer` | char |  | Employer |
| `l10n_ch_first_name` | char |  | First name |
| `l10n_ch_gender_id` | → `l10n_ch.gender` |  | Gender |
| `l10n_ch_house_number_suffix` | char |  | House number suffix: For example a in 12a. |
| `l10n_ch_is_swiss` | boolean |  | Swiss citizen *(computed)* |
| `l10n_ch_last_name` | char |  | Last name |
| `l10n_ch_legal_form_id` | → `l10n_ch.legal.form` |  | Legal form |
| `l10n_ch_legal_form_registered` | boolean |  | In the commercial register: Legal forms of group 01, entered in the commercial register. *(computed)* |
| `l10n_ch_letter_salutation` | char |  | Letter salutation *(computed)* |
| `l10n_ch_marital_status_id` | → `l10n_ch.marital.status` |  | Marital status |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Municipality: Municipality of the address, from the official locality register. |
| `l10n_ch_name_addition` | char |  | Name addition: Extra line in the address block. |
| `l10n_ch_nationality_id` | → `res.country` |  | Nationality |
| `l10n_ch_place_of_origin` | char |  | Place of origin: Of Swiss citizens; several separated by commas, the canton of origin belongs to the first. |
| `l10n_ch_po_box` | char |  | PO box: Number of the PO box. |
| `l10n_ch_po_box_only` | boolean |  | PO box without number |
| `l10n_ch_reported_date` | date |  | Reported on: When the change of address was reported. |
| `l10n_ch_residence_permit_agreement` | selection |  | Permit agreement: Subcategory of eCH-0006; empty when not known. |
| `l10n_ch_residence_permit_expired` | boolean |  | Residence permit expired *(computed)* |
| `l10n_ch_residence_permit_id` | → `l10n_ch.residence.permit` |  | Residence permit |
| `l10n_ch_residence_permit_until` | date |  | Residence permit until |
| `l10n_ch_salutation` | char |  | Salutation *(computed)* |
| `l10n_ch_uid` | char |  | UID: Swiss enterprise identification number, CHE-123.456.789. Kept in the identifier CH_EN. |
| `l10n_ch_zefix_pending` | boolean |  | Waiting for ZEFIX |
| `l10n_ch_zefix_status` | selection |  | Commercial register status |
| `l10n_ch_zefix_updated_at` | datetime |  | Updated from ZEFIX |
| `type` | selection |  | Address Type |


### atrion.communication

atrion: communication. Module `atrion_parties, atrion_privacy`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `communication_type_code` | char |  | Type code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(computed)* |
| `communication_type_id` | → `atrion.master.communication.type` | yes | Type |
| `note` | char |  | Note: For example: only in the evening. |
| `partner_id` | → `res.partner` | yes | Contact |
| `sequence` | integer |  | Sequence |
| `value` | char | yes | Value |


### res.partner.bank

Odoo model. Only the fields atrion and its modules add or change are listed here.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_date_end` | date |  | Valid until |
| `atrion_date_start` | date |  | Valid from |
| `atrion_holder_address` | char |  | Holder address: Address of a different account holder. |
| `atrion_note` | char |  | Note |
| `atrion_own_mandate_ids` | ⇄ `atrion.mandate` |  | Mandates: The mandates whose company holds this account. *(computed)* |
| `atrion_usage_id` | → `atrion.master.bank.usage` |  | Usage |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `l10n_ch_bank_id` | → `l10n_ch.bank` |  | Bank (master): The bank of the IID in the SIX bank master, set from the IBAN. |
| `l10n_ch_bank_notice` | selection |  | Bank notice |
| `l10n_ch_bank_notice_text` | char |  | Bank notice text *(computed)* |
| `l10n_ch_country_entered` | boolean |  | Country entered: Somebody chose another country than the one of the bank or of the holder: it stays. |
| `l10n_ch_iid` | integer |  | IID: Positions 5 to 9 of a Swiss or Liechtenstein IBAN. |


## Organisation

The management company is the one `res.company` with `atrion_is_management_company`. Management units divide it. Teams (Permissions app) look after mandates.

### res.company

Odoo model. Only the fields atrion and its modules add or change are listed here.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `account_return_periodicity` | selection | yes | Delay units: Periodicity |
| `atrion_is_management_company` | boolean |  | Management company: The real estate management firm itself, as opposed to the companies of its mandates. |
| `atrion_mandate_id` | → `atrion.mandate` |  | Mandate: Set for the company of a mandate. |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `extract_bank_statement_digitalization_mode` | selection |  | Digitization mode on bank statements |
| `extract_in_invoice_digitalization_mode` | selection |  | Digitization mode on vendor bills |


### atrion.management.unit

atrion: management unit. Module `atrion_base, atrion_documents, atrion_properties`, inherits `atrion.master.mixin`, `atrion.team.link.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `code` | char | yes | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `letterhead_color` | char | yes | Color: Color of the name and the titles, e.g. #0B1F3A. |
| `letterhead_font` | selection | yes | Font |
| `letterhead_footer` | text |  | Footer: At the bottom of every page; the sender line when empty. |
| `letterhead_line_color` | char | yes | Color of the lines: Color of the lines in tables and above the footer, e.g. #C3CFDB. |
| `letterhead_logo` | binary |  | Logo: Shown at the top of the documents instead of the name. |
| `letterhead_logo_base64` | text |  | Logo (base64): The image file (PNG, JPEG or SVG), base64 encoded; null removes the logo. *(computed)* |
| `letterhead_place` | char |  | Place: In front of the date; the city of the unit when empty. |
| `letterhead_sender` | text |  | Sender: The lines at the top right of the documents; the address of the unit when empty. |
| `letterhead_sender_line` | char |  | Sender line: One line above the recipient in the address window; name and address of the unit when empty. |
| `letterhead_window` | selection | yes | Address window: Side of the window of the envelopes; SN 010130 allows both. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(computed)* |
| `management_company_id` | → `res.company` | yes | Management company |
| `mandate_count` | integer |  | Number of mandates *(computed)* |
| `name` | char | yes | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(computed)* |
| `partner_id` | → `res.partner` |  | Address: Address and sender of letters from this unit. |
| `property_count` | integer |  | Number of properties *(computed)* |
| `sequence` | integer |  | Sequence |
| `team_ids` | ⇄ `atrion.team` |  | Teams: The teams that work for this management unit; their members see its mandates. |
| `unit_count` | integer |  | Number of units *(computed)* |


### atrion.team

atrion: team. Module `atrion_base`, inherits `atrion.archive.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.team.link.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `clerk_user_ids` | ⇄ `res.users` |  | Clerk: The members whose role does the daily work. |
| `code` | char |  | Code: Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `email` | char |  | E-mail |
| `management_unit_ids` | ⇄ `atrion.management.unit` |  | Management units: The team works for every mandate of these management units. |
| `mandate_count` | integer |  | Number of mandates: The mandates the team is attached to, directly or through a management unit. *(computed)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandates: The mandates the team is attached to directly. |
| `member_ids` | ⇇ `atrion.team.member` |  | Members |
| `name` | char | yes | Name |
| `phone` | char |  | Phone |
| `responsible_user_ids` | ⇄ `res.users` |  | Responsible: The members whose role answers for the mandates of the team. |
| `sequence` | integer |  | Sequence |
| `user_ids` | ⇄ `res.users` |  | People |


### res.users

Odoo model. Only the fields atrion and its modules add or change are listed here.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_management_unit_ids` | ⇄ `atrion.management.unit` |  | Management units: The management units the teams of the user are attached to: an atrion User sees their mandates. *(computed)* |
| `atrion_team_ids` | ⇄ `atrion.team` |  | Teams: The teams the user is a member of. |
| `atrion_team_member_ids` | ⇇ `atrion.team.member` |  | Teams and roles |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |


## Portfolio

A property belongs to a mandate, has buildings and consists of units. Ownership, target rent and allocation keys are time slices with a start and an end.

### atrion.property

atrion: property. Module `atrion_contracts, atrion_documents, atrion_properties, atrion_quality, atrion_receivables`, inherits `atrion.chosen.mandates.mixin`, `atrion.contract.rent.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `atrion.vat.option.mixin`, `l10n_ch.address.mixin`, `mail.activity.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `allocation_keys_html` | html |  | Allocation keys *(computed)* |
| `analytic_account_id` | → `account.analytic.account` |  | Analytic account: Created with the property in the plan «Real estate» of the mandate company; code and name follow the property. |
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `atrion_document_count` | integer |  | Number of documents *(computed)* |
| `atrion_documents_folder_id` | → `documents.document` |  | Folder of the documents |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `before_end` | json |  | Before the end: What ended with the property, to bring it back when the end is taken back. |
| `building_count` | integer |  | Number of buildings *(computed)* |
| `building_ids` | ⇇ `atrion.building` |  | Buildings |
| `canton_id` | → `res.country.state` |  | Canton |
| `city` | char | yes | City |
| `city_id` | → `res.city` |  | Locality: The official locality of the postcode. |
| `company_id` | → `res.company` |  | Company |
| `condominium_house_html` | html |  | House view *(computed)* |
| `condominium_unit_ids` | ⇇ `atrion.unit` |  | Condominium units: The active units, from the top floor down. *(computed)* |
| `contract_rent` | monetary |  | Contract rent per month: Gross rent per month of the leases that run today. *(computed)* |
| `contract_rent_currency_id` | → `res.currency` |  | Currency of the contract rent *(computed)* |
| `country_id` | → `res.country` | yes | Country |
| `currency_id` | → `res.currency` |  | Currency *(computed)* |
| `date_end` | date |  | End of management |
| `date_start` | date | yes | Start of management |
| `egrid` | char |  | EGRID: Federal land register id of the plot: CH and 12 digits. |
| `end_reason` | text |  | End reason: Why the management of the property ends. |
| `is_condominium` | boolean |  | Condominium: The mandate is of type condominium ownership: units have owners of their own. *(computed)* |
| `l10n_ch_bfs_number` | integer |  | BFS number *(computed)* |
| `l10n_ch_house_number_suffix` | char |  | House number suffix: For example a in 12a. |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Municipality: Municipality of the address, from the official locality register. |
| `lease_count` | integer |  | Number of leases *(computed)* |
| `lease_notice_dates` | char |  | Customary termination dates: Days of the year leases are terminated to at this place, e.g. 31.3., 30.9.; proposed for new leases instead of the dates of the lease type. |
| `mandate_id` | → `atrion.mandate` | yes | Mandate |
| `mandate_number` | char |  | Mandate number *(computed)* |
| `market_value` | monetary |  | Market value |
| `mortgage_ids` | ⇇ `atrion.property.mortgage` |  | Mortgages |
| `mortgage_total` | monetary |  | Mortgages today: Sum of the mortgages running today. *(computed)* |
| `name` | char | yes | Name: Proposed from street and number when left empty. |
| `note` | html |  | Description |
| `number` | char | yes | Number: Unique in the whole instance; proposed from the sequence when left empty. |
| `number_sort` | integer |  | Number (for sorting) |
| `owner_count` | integer |  | Owners today: Number of parties that own the property today. *(computed)* |
| `owner_count_label` | char |  | Owners today (text) *(computed)* |
| `owner_differs` | boolean |  | Owners differ from the legal owner: Today's owners are not just the legal owner of the mandate. Only a hint: allowed, e.g. when an heir sold a share. *(computed)* |
| `owner_differs_hint` | html |  | Owner hint *(computed)* |
| `owner_share` | float |  | Owned today (%): Sum of the shares of today's owners, in %. *(computed)* |
| `owner_share_label` | char |  | Owned today (text) *(computed)* |
| `ownership_bar` | html |  | Shares today *(computed)* |
| `ownership_form_hint` | char |  | Form of ownership hint *(computed)* |
| `ownership_form_id` | → `atrion.master.ownership.form` |  | Form of ownership: As in the land register. Proposed from the parties that own the property today: one party sole ownership, several co-ownership, a community of heirs or a simple partnership joint ownership, a condominium mandate condominium ownership. Change it where the land register says otherwise. |
| `ownership_form_manual` | boolean |  | Form of ownership set by hand |
| `ownership_hint` | char |  | Ownership hint *(computed)* |
| `ownership_ids` | ⇇ `atrion.property.ownership` |  | Ownership |
| `ownership_incomplete` | boolean |  | Ownership incomplete: Today's owners hold less than 100 %. *(computed)* |
| `property_type_id` | → `atrion.master.property.type` | yes | Property type |
| `state` | selection | yes | Status |
| `state_id` | → `res.country.state` |  | State |
| `street_name` | char | yes | Street |
| `street_number` | char |  | House number |
| `target_rent_count` | integer |  | Units with a target rent *(computed)* |
| `tax_value` | monetary |  | Tax value |
| `unit_count` | integer |  | Number of units *(computed)* |
| `unit_ids` | ⇇ `atrion.unit` |  | Units |
| `units_without_owner` | integer |  | Units without an owner *(computed)* |
| `vacancy_count` | integer |  | Vacant units: Units vacant today for a reason that counts in the vacancy rate. *(computed)* |
| `value_quota_deviates` | boolean |  | Value quotas do not add up: The value quotas of the active units do not add up to 1000 ‰. *(computed)* |
| `value_quota_label` | char |  | Value quotas *(computed)* |
| `value_quota_total` | float |  | Sum of the value quotas (‰) *(computed)* |
| `vat_option` | boolean |  | Opted for VAT: Opted for VAT today, from the period below. *(computed)* |
| `vat_option_art22` | boolean |  | Genuine option (art. 22 VAT Act): The rents are taxed by a genuine option under art. 22 VAT Act («echt optiert» in Rimo R5). |
| `vat_option_end` | date |  | Opted for VAT until |
| `vat_option_full` | boolean |  | Opted for the whole property (100 %): The option covers every unit: the input tax share of the property is 100 % («optiert100» in Rimo R5). |
| `vat_option_start` | date |  | Opted for VAT from |
| `zip` | char | yes | Postcode |


### atrion.building

atrion: building. Module `atrion_documents, atrion_properties, atrion_quality`, inherits `atrion.archive.mixin`, `atrion.chosen.mandates.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `l10n_ch.address.mixin`, `mail.activity.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `atrion_document_count` | integer |  | Number of documents *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `city` | char | yes | City |
| `city_id` | → `res.city` |  | Locality: The official locality of the postcode. |
| `company_id` | → `res.company` |  | Company |
| `country_id` | → `res.country` | yes | Country |
| `currency_id` | → `res.currency` |  | Currency *(computed)* |
| `egid` | integer |  | EGID: Federal building id (GWR): 1 to 999 999 999. |
| `floors_above` | integer |  | Floors above ground |
| `floors_below` | integer |  | Floors below ground |
| `group` | char |  | Group: Estate or block the building belongs to, e.g. «Überbauung Seepark». |
| `gwr_checked_at` | datetime |  | Checked in the GWR |
| `insurance_value` | monetary |  | Insurance value |
| `insurance_value_date` | date |  | Insurance value as of |
| `l10n_ch_bfs_number` | integer |  | BFS number *(computed)* |
| `l10n_ch_house_number_suffix` | char |  | House number suffix: For example a in 12a. |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Municipality: Municipality of the address, from the official locality register. |
| `mandate_id` | → `atrion.mandate` |  | Mandate *(computed)* |
| `name` | char | yes | Name: Proposed from street and number when left empty. |
| `note` | text |  | Note: Internal; never in the lease or in a letter. |
| `property_id` | → `atrion.property` | yes | Property |
| `property_number` | char |  | Property number: Unique in the whole instance; proposed from the sequence when left empty. *(computed)* |
| `property_state` | selection |  | Status of the property *(computed)* |
| `state_id` | → `res.country.state` |  | Canton |
| `street_name` | char | yes | Street |
| `street_number` | char |  | House number |
| `unit_count` | integer |  | Number of units *(computed)* |
| `unit_ids` | ⇇ `atrion.unit` |  | Units |
| `volume_m3` | float |  | Volume (m³) |
| `year_built` | integer |  | Year built |
| `year_renovated` | integer |  | Year renovated |
| `zip` | char | yes | Postcode |


### atrion.unit

atrion: unit. Module `atrion_contracts, atrion_documents, atrion_properties, atrion_quality`, inherits `atrion.archive.mixin`, `atrion.chosen.mandates.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `admin_number` | char |  | Administrative dwelling number |
| `allocation_keys_html` | html |  | Allocation keys *(computed)* |
| `ancillary_room_ids` | ⇇ `atrion.unit.ancillary.room` |  | Ancillary rooms: Rooms the tenant uses alone, e.g. cellar compartment K 05. |
| `area_m2` | float |  | Area (m²): Lettable area. |
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `atrion_document_count` | integer |  | Number of documents *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `building_id` | → `atrion.building` |  | Building: Required except for outdoor units, e.g. an outdoor parking space. |
| `building_name` | char |  | Building name: Proposed from street and number when left empty. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `currency_id` | → `res.currency` |  | Currency *(computed)* |
| `end_reason` | char |  | End reason: Why the unit ended, given when it was archived. |
| `equipment_ids` | ⇄ `atrion.master.equipment` |  | Equipment: What the unit has, e.g. dishwasher, balcony, parquet. |
| `ewid` | integer |  | EWID: Federal dwelling id (GWR) within the building's EGID: 1 to 999. |
| `external_number_ids` | ⇇ `atrion.unit.external.number` |  | External numbers |
| `first_target_charges` | monetary |  | Ancillary costs on account: Heating and ancillary costs on account per month. *(computed)* |
| `first_target_needed` | boolean |  | First Target Needed *(computed)* |
| `first_target_net` | monetary |  | Target net rent: Net rent per month the unit is to be let for. *(computed)* |
| `first_target_rent` | json |  | First target rent *(computed)* |
| `first_target_start` | date |  | Target rent from *(computed)* |
| `first_vacancy_start` | date |  | Start of the first vacancy: Kept when another occupancy takes the place of the first vacancy, to bring it back when that one moves. |
| `fit_out_standard_id` | → `atrion.master.fit.out.standard` |  | Fit-out standard: How the unit is fitted out, e.g. upscale. |
| `floor_id` | → `atrion.master.floor` |  | Floor |
| `full_number` | char |  | Full number: Property and unit number, e.g. 12/101. |
| `is_condominium` | boolean |  | Condominium: The mandate is of type condominium ownership: units have owners of their own. *(computed)* |
| `key_override_ids` | ⇇ `atrion.unit.key.override` |  | Key overrides |
| `lease_charges` | monetary |  | Ancillary costs of the lease: Ancillary costs per month, on account and at a flat rate. *(computed)* |
| `lease_count` | integer |  | Number of leases *(computed)* |
| `lease_date_end` | date |  | Let until *(computed)* |
| `lease_date_start` | date |  | Let since *(computed)* |
| `lease_gross` | monetary |  | Gross rent of the lease: Net rent and ancillary costs per month. *(computed)* |
| `lease_id` | → `atrion.lease` |  | Lease today *(computed)* |
| `lease_ids` | ⇇ `atrion.lease` |  | Leases |
| `lease_name` | char |  | Name in the lease: Default: the name. |
| `lease_net` | monetary |  | Net rent of the lease: Net rent per month, discounts subtracted. *(computed)* |
| `lease_note` | text |  | Note for the lease |
| `lease_rent_difference` | monetary |  | Difference to the target rent: Net rent minus target net rent; empty without one of them. *(computed)* |
| `lease_rent_id` | → `atrion.lease.rent` |  | Rent of the lease today *(computed)* |
| `lease_sequence` | integer |  | Last lease number: Running number of the last lease of the unit; a number is never given twice. |
| `lease_tenant_id` | → `atrion.party` |  | Current tenant *(computed)* |
| `mandate_id` | → `atrion.mandate` |  | Mandate *(computed)* |
| `name` | char | yes | Name: Proposed from type, rooms, floor and position, e.g. «3.5-room apartment, 2nd floor left». |
| `note` | text |  | Note: Internal; never in the lease or in a letter. |
| `number` | char | yes | Number: Unique in the property; the next free number when left empty. |
| `number_sort` | integer |  | Number (for sorting) |
| `occupancy_count` | integer |  | Number of occupancies *(computed)* |
| `occupancy_id` | → `atrion.occupancy` |  | Occupancy today *(computed)* |
| `occupancy_ids` | ⇇ `atrion.occupancy` |  | Occupancy |
| `occupancy_state` | selection |  | Status: Derived from the occupancy only, never set by hand; brought up to date every night. |
| `oto_id` | char |  | OTO-ID: Id of the fibre outlet: the open external number of kind «Fibre (OTO)». |
| `owner_address` | char |  | Address of the owner *(computed)* |
| `owner_ids` | ⇇ `atrion.unit.ownership` |  | Owners |
| `owner_occupied_label` | char |  | Use: Whether the owner lives in the unit, otherwise the status of the unit today. *(computed)* |
| `owner_since` | date |  | Owner since *(computed)* |
| `owner_today_ids` | ⇄ `atrion.party` |  | Owners today *(computed)* |
| `owner_today_label` | char |  | Owner: The parties that own the unit today. *(computed)* |
| `physical_number` | char |  | Physical dwelling number |
| `position` | char |  | Position: Left, middle, right, ... |
| `predecessor_ids` | ⇄ `atrion.unit` |  | Follows: Units this one replaces: merged into it or split from them. |
| `property_id` | → `atrion.property` | yes | Property |
| `property_number` | char |  | Property number: Unique in the whole instance; proposed from the sequence when left empty. *(computed)* |
| `property_state` | selection |  | Status of the property *(computed)* |
| `room_height` | float |  | Room height (m) |
| `rooms` | float |  | Rooms |
| `shared_facility_ids` | ⇄ `atrion.master.shared.facility` |  | Shared use: Rooms and areas the tenant shares with others, e.g. laundry room. |
| `successor_ids` | ⇄ `atrion.unit` |  | Followed by: Units that replace this one when it was merged with another or split. By the rule of the Federal Statistical Office (BFS), a merged or split dwelling gets a new EWID in the GWR and the old one is not given again; a new administrative number follows the same rule. |
| `target_charges` | monetary |  | Ancillary costs: Ancillary costs per month, on account and at a flat rate. *(computed)* |
| `target_gross` | monetary |  | Gross rent: Net rent and ancillary costs per month. *(computed)* |
| `target_net` | monetary |  | Net rent: Net rent per month, discounts subtracted. *(computed)* |
| `target_net_per_m2_year` | monetary |  | Net per m² and year: Net rent of a year divided by the area of the unit; empty without area. *(computed)* |
| `target_rent_html` | html |  | Rent today *(computed)* |
| `target_rent_id` | → `atrion.unit.target.rent` |  | Target rent today *(computed)* |
| `target_rent_ids` | ⇇ `atrion.unit.target.rent` |  | Target rents |
| `target_rent_start` | date |  | Valid from *(computed)* |
| `unit_ref` | char |  | Unit reference: The full number; searching accepts 12/101, 12-101 and 12 101. *(computed)* |
| `unit_type_has_ewid` | boolean |  | Unit type has an EWID: A dwelling of the federal register of buildings and dwellings (GWR). *(computed)* |
| `unit_type_id` | → `atrion.master.unit.type` | yes | Unit type |
| `unit_type_outdoor` | boolean |  | Outdoor unit: Not in a building, e.g. an outdoor parking space. *(computed)* |
| `usage_id` | → `atrion.master.unit.usage` | yes | Usage |
| `vacancy_reason_id` | → `atrion.master.vacancy.reason` |  | Vacancy reason: Reason of the vacancy today; when the unit is created, the reason of its first vacancy (default «vacant», «first letting» for a new building). *(computed)* |
| `vacant_since` | date |  | Vacant since *(computed)* |
| `value_quota` | float |  | Value quota (‰): Share in a condominium, per mille. |


### atrion.property.ownership

atrion: ownership of a property. Module `atrion_properties`, inherits `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.share.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `correction_note` | text |  | Correction note |
| `date_end` | date |  | Owner until: Last day it holds; empty while it is open. |
| `date_start` | date | yes | Owner from |
| `default_owner` | boolean |  | Default from the mandate: The legal owner of the mandate, set when the property was created. While the property is a draft, the first owner added replaces it. |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | End reason: Sale, inheritance, ... |
| `is_current` | boolean |  | Current: Holds today. *(computed)* |
| `is_lessor` | boolean |  | Lessor: Lessor in the leases of the property. |
| `mandate_id` | → `atrion.mandate` |  | Mandate *(computed)* |
| `note` | char |  | Note |
| `party_id` | → `atrion.party` | yes | Owner: A person, company or community. |
| `property_id` | → `atrion.property` | yes | Property |
| `share` | char | yes | Share: A fraction as in the land register, for example 1/3 or 50/1000; 1/1 is the whole. |
| `share_percent` | float |  | Share (%): The share in percent, rounded. Calculated from the fraction. |


### atrion.unit.ownership

atrion: owner of a condominium unit. Module `atrion_properties`, inherits `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.share.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `correction_note` | text |  | Correction note |
| `date_end` | date |  | Owner until: Last day it holds; empty while it is open. |
| `date_start` | date | yes | Owner from |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | End reason: Sale, inheritance, ... |
| `is_current` | boolean |  | Current: Holds today. *(computed)* |
| `note` | char |  | Note |
| `owner_occupied` | boolean |  | Lives there: The owner lives in the unit. |
| `party_id` | → `atrion.party` | yes | Owner: A person, company or community, e.g. a married couple. |
| `property_id` | → `atrion.property` |  | Property |
| `share` | char | yes | Share: A fraction as in the land register, for example 1/3 or 50/1000; 1/1 is the whole. |
| `share_percent` | float |  | Share (%): The share in percent, rounded. Calculated from the fraction. |
| `unit_id` | → `atrion.unit` | yes | Unit |


### atrion.unit.target.rent

atrion: target rent of a unit. Module `atrion_properties`, inherits `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.rent.mixin`, `atrion.time.slice.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `charges` | monetary |  | Ancillary costs: Ancillary costs per month, on account and at a flat rate. |
| `company_id` | → `res.company` |  | Company |
| `correction_note` | text |  | Correction note |
| `currency_id` | → `res.currency` |  | Currency *(computed)* |
| `date_end` | date |  | Valid until: Last day it holds; empty while it is open. |
| `date_start` | date | yes | Valid from |
| `gross` | monetary |  | Gross rent: Net rent and ancillary costs per month. |
| `is_current` | boolean |  | Current: Holds today. *(computed)* |
| `line_ids` | ⇇ `atrion.unit.target.rent.line` |  | Components |
| `mandate_id` | → `atrion.mandate` |  | Mandate |
| `net` | monetary |  | Net rent: Net rent per month, discounts subtracted. |
| `net_per_m2_year` | monetary |  | Net per m² and year: Net rent of a year divided by the area of the unit; empty without area. *(computed)* |
| `note` | char |  | Note |
| `property_id` | → `atrion.property` |  | Property |
| `unit_id` | → `atrion.unit` | yes | Unit |


### atrion.unit.target.rent.line

atrion: component of a target rent. Module `atrion_properties`, inherits `atrion.rent.line.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `amount` | monetary | yes | Amount per month: CHF per month, never negative: a discount is subtracted by its component. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `component_id` | → `atrion.master.rent.component` | yes | Component |
| `currency_id` | → `res.currency` |  | Currency *(computed)* |
| `rent_id` | → `atrion.unit.target.rent` | yes | Target rent |
| `sequence` | integer |  | Sequence |


### atrion.unit.ancillary.room

atrion: ancillary room of a unit. Module `atrion_properties`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `area_m2` | float |  | Area (m²) |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `number` | char |  | Number: Number of the room, e.g. K 05. |
| `property_id` | → `atrion.property` |  | Property *(computed)* |
| `room_type_id` | → `atrion.master.ancillary.room.type` | yes | Kind |
| `room_unit_id` | → `atrion.unit` |  | Unit of the room: When the room is a unit of its own, e.g. a cellar of type ancillary room. |
| `sequence` | integer |  | Sequence |
| `unit_id` | → `atrion.unit` | yes | Unit |


### atrion.unit.external.number

atrion: external number of a unit. Module `atrion_properties`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `date_end` | date |  | Until: Empty while the number is valid. |
| `date_start` | date |  | From: Empty when nobody knows since when. |
| `is_current` | boolean |  | Current: Holds today. *(computed)* |
| `kind_id` | → `atrion.master.external.number.kind` | yes | Kind |
| `number` | char | yes | Number |
| `provider_id` | → `atrion.party` |  | Provider of the number: Who gave the number, e.g. the meter reading company. |
| `unit_id` | → `atrion.unit` | yes | Unit |


### atrion.unit.key.override

atrion: override of an allocation key of a unit. Module `atrion_properties`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `date_end` | date |  | Until: Empty while the override holds; afterwards the default holds again. |
| `date_start` | date | yes | From |
| `is_current` | boolean |  | Current: Holds today. *(computed)* |
| `key_id` | → `atrion.master.allocation.key` | yes | Key |
| `note` | char |  | Reason: Why the value differs from the default. |
| `unit_id` | → `atrion.unit` | yes | Unit |
| `value` | float | yes | Value |


### atrion.property.mortgage

atrion: mortgage of a property. Module `atrion_properties`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `amount` | monetary | yes | Amount |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `collateral` | char |  | Collateral: Mortgage note or other security in the land register, e.g. register mortgage note CHF 2,000,000, 1st rank. |
| `company_id` | → `res.company` |  | Company |
| `currency_id` | → `res.currency` |  | Currency *(computed)* |
| `date_end` | date |  | Until: End of the term; empty for a mortgage without fixed term. |
| `date_start` | date | yes | From |
| `interest_rate` | float |  | Interest rate (%): Rate per year in percent, e.g. 1.85; for a SARON mortgage the margin. |
| `is_current` | boolean |  | Current: Holds today. *(computed)* |
| `lender_id` | → `atrion.party` | yes | Lender: Who lends the money, usually a bank. |
| `mortgage_type_id` | → `atrion.master.mortgage.type` | yes | Kind |
| `note` | char |  | Note |
| `notice_months` | integer |  | Notice period (months): For a mortgage without fixed term, e.g. 3 or 6. |
| `property_id` | → `atrion.property` | yes | Property |


## Leases

A lease covers exactly one unit; `main_lease_id` links a parking space to the apartment, for example. Tenancy, rent, deposit, guarantee and termination are models of their own with their own history. `atrion.occupancy` and `atrion.rent.roll` are database views: they show what follows from leases and units and cannot be written.

### atrion.lease

atrion: lease. Module `atrion_contracts, atrion_documents, atrion_lease_forms, atrion_receivables`, inherits `atrion.chosen.mandates.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `atrion.vat.option.mixin`, `mail.activity.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `activated` | boolean |  | Was activated: Also after its end and in the archive; a draft archived as such never ran. |
| `active` | boolean |  | Active |
| `agreements` | html |  | Special agreements |
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `atrion_document_count` | integer |  | Number of documents *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `correspondence_address` | text |  | Address for letters *(computed)* |
| `correspondence_contact_for_id` | → `atrion.party` |  | Contact for letters given for: The tenant the contact was chosen for: a later tenant does not take it over. |
| `correspondence_contact_id` | → `res.partner` |  | Contact for letters |
| `correspondence_to` | selection | yes | Letters to: The address of the property holds from the start to the end of the lease. |
| `covered_by_deposit_ids` | ⇄ `atrion.lease.deposit` |  | Covered by deposits |
| `currency_id` | → `res.currency` |  | Currency *(computed)* |
| `current_lessor_id` | → `atrion.party` |  | Landlord today: Owner of the property who is the lessor today, e.g. after a sale. *(computed)* |
| `date_end` | date |  | End of the lease: The last day once it is known: from a termination, or the end of the management. |
| `date_fixed_end` | date |  | Fixed term until: Empty: for an indefinite time. |
| `date_signed` | date |  | Date of the lease: When the lease was signed. |
| `date_start` | date | yes | Start of the lease |
| `deposit_ids` | ⇇ `atrion.lease.deposit` |  | Deposits |
| `deposit_to_release` | boolean |  | Deposit to release *(computed)* |
| `family_home` | boolean |  | Family home: Home of a family: a termination needs the consent of both spouses or partners and is served to each of them (Art. 266m and 266n OR). |
| `furnished_room` | boolean |  | Furnished room: A furnished room let by itself: two weeks' notice are enough (Art. 266e OR). |
| `guarantee_ids` | ⇇ `atrion.lease.guarantee` |  | Guarantees |
| `handed_over` | boolean |  | Management handed over: The lease went to the next management with the property: it was not terminated. |
| `index_clause` | boolean |  | Index lease: The rent follows the consumer price index (Art. 269b OR). |
| `index_clause_below` | boolean |  | May fall below the first rent |
| `index_clause_flat_rates` | boolean |  | Flat rates follow the index |
| `index_clause_interval` | integer |  | Months between two adjustments |
| `index_clause_max_rent` | monetary |  | Highest net rent: Per month; 0: none agreed. |
| `index_clause_month` | integer |  | Adjusted in the month: 1 to 12; 0: in any month. |
| `index_clause_notice` | integer |  | Announced ahead |
| `index_clause_notice_unit` | selection |  | Announced ahead in |
| `index_clause_share` | float |  | Share of inflation charged (%): How much of a change of the index the rent follows; 100: all of it. |
| `index_clause_threshold` | float |  | Threshold in points: The index has to change by this much before the rent is adjusted. |
| `initial_form_checksum` | char |  | Checksum of the filled form: Tells whether the lease still is what the form says. |
| `initial_form_document_id` | → `documents.document` |  | Filed form *(computed)* |
| `initial_form_first_letting` | boolean |  | First letting: The unit was never let before: there is no previous rent. |
| `initial_form_handed_over_id` | → `documents.document` |  | Form handed over: A form filed later has to be handed over too. |
| `initial_form_handed_over_on` | date |  | Handed over on: Day the tenants received the official form: when they take over the unit at the latest. |
| `initial_form_improvements` | boolean |  | Increase for improvements: The rent rises because of improvements that add value. |
| `initial_form_increase_reason` | text |  | Reason for the increase: Required when the initial rent is higher than the previous one, and for a first letting. In the language of the form. |
| `initial_form_late` | boolean |  | Handed over too late *(computed)* |
| `initial_form_previous_advance` | monetary |  | Previous ancillary costs on account |
| `initial_form_previous_cost_level` | date |  | Cost level of the previous rent: Cost increases are settled until this day. |
| `initial_form_previous_flat` | monetary |  | Previous ancillary costs at a flat rate |
| `initial_form_previous_index_id` | → `l10n_ch.price.index` |  | Price index of the previous rent |
| `initial_form_previous_lease_id` | → `atrion.lease` |  | Previous lease: The lease of the unit before this one; the form takes its last rent. *(computed)* |
| `initial_form_previous_net` | monetary |  | Previous net rent |
| `initial_form_previous_rate` | float |  | Reference interest rate of the previous rent (%) |
| `initial_form_previous_since` | date |  | Previous rent since |
| `initial_form_previous_until` | date |  | Previous rent until |
| `initial_form_reason` | selection |  | Why it is to be checked *(computed)* |
| `initial_form_reservations` | text |  | Reservations: For later increases, from the previous lease or the last adjustment. |
| `initial_form_state` | selection |  | Official form: Official form for the initial rent (Art. 270 para. 2 CO). Outdated: the lease is no longer what the filed form says, for example the rent, the start or a tenant. *(computed)* |
| `initial_form_subsidies` | selection |  | Subsidies for improvements: Only when the rent rises because of improvements that add value: whether public subsidies were received. |
| `invoice_address` | text |  | Address for invoices *(computed)* |
| `invoice_contact_for_id` | → `atrion.party` |  | Contact for invoices given for: The tenant the contact was chosen for: a later tenant does not take it over. |
| `invoice_contact_id` | → `res.partner` |  | Contact for invoices |
| `invoice_to` | selection | yes | Invoices to: Address of the tenant: its invoice address, else where the letters go. |
| `joint_liability` | boolean |  | Joint liability: The members of a community, e.g. a couple, are each liable for the whole rent. |
| `lease_type_code` | char |  | Lease type code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(computed)* |
| `lease_type_id` | → `atrion.master.lease.type` | yes | Lease type: Proposed from the type and usage of the unit when left out. |
| `lessor_id` | → `atrion.party` |  | Landlord: Owner of the property who is the lessor when the lease starts. *(computed)* |
| `main_lease_id` | → `atrion.lease` |  | Main lease: The lease this one goes with, e.g. that of the flat for a parking space. |
| `mandate_id` | → `atrion.mandate` |  | Mandate |
| `min_end_landlord` | date |  | Earliest end for the landlord: Minimum term: the landlord can end the lease on this day at the earliest. |
| `min_end_tenant` | date |  | Earliest end for the tenant: Minimum term: the tenant can end the lease on this day at the earliest. |
| `needs_successor` | boolean |  | Notice given, no successor *(computed)* |
| `note` | text |  | Note |
| `notice_dates` | char |  | Termination dates: Days of the year the lease may be terminated to, e.g. 31.3., 30.6., 30.9.; empty: every end of a month. |
| `notice_months` | integer |  | Notice period (months): Proposed by the lease type. |
| `notice_weeks` | integer |  | Notice period (weeks): Instead of months, e.g. for a parking space. |
| `number` | char |  | Number: Number of the unit and a running number, e.g. 12/101-3 for its third lease. Never given twice; it stays when the number of the unit changes. |
| `occupancy_ids` | ⇇ `atrion.occupancy` |  | Occupancy |
| `option_count` | integer |  | How many times |
| `option_date` | date |  | Extends from: The day from which the option extends the lease. |
| `option_kind` | selection |  | Option to extend |
| `option_months` | integer |  | Extends by (months) |
| `option_until` | date |  | Exercised by: The last day the tenant can exercise the option. |
| `persons` | integer |  | Number of persons |
| `previous_tenant_number` | char |  | Previous tenant number: Number of the tenant in the legacy system, only to search for it. |
| `property_id` | → `atrion.property` |  | Property |
| `purpose` | char |  | Purpose of use |
| `rent_ids` | ⇇ `atrion.lease.rent` |  | Rents |
| `rent_step_warning` | text |  | Rents agreed in advance: Why the increases agreed in advance would not be valid (Art. 269c OR). *(computed)* |
| `room_ids` | ⇇ `atrion.lease.room` |  | Ancillary rooms for sole use |
| `secondary_lease_ids` | ⇇ `atrion.lease` |  | Linked leases |
| `separately_terminable` | boolean |  | Can be terminated separately: Whether this linked lease can end without its main lease. |
| `several_liable` | boolean |  | Several liable parties: The tenant has several members who are jointly liable, or there is a guarantee. *(computed)* |
| `shared_facility_ids` | ⇄ `atrion.master.shared.facility` |  | For shared use |
| `state` | selection | yes | Status |
| `status` | selection |  | Status today: The status with the notice: given from the termination to the last day. |
| `successor_id` | → `atrion.lease` |  | Successor: The next lease of the unit after the end of this one, also in draft. *(computed)* |
| `tenancy_ids` | ⇇ `atrion.lease.tenancy` |  | Tenants |
| `tenant_id` | → `atrion.party` |  | Tenant: The tenant party today; before the start of the lease the first one, after its end the last one. *(computed)* |
| `tenant_membership_ids` | ⇄ `atrion.party.membership` |  | Members: Who belongs to the tenant party today, before the start of the lease on its first day. *(computed)* |
| `tenant_type_code` | char |  | Type of the tenant: Fixed technical key; REST, MCP and the importer refer to the value by it. *(computed)* |
| `tenant_uid` | char |  | UID of the tenant: Swiss enterprise identification number, CHE-123.456.789. Kept in the identifier CH_EN. *(computed)* |
| `termination_hint` | text |  | Hint on the linked leases: Which linked lease goes on alone after a termination. *(computed)* |
| `termination_id` | → `atrion.lease.termination` |  | Termination: The termination that holds; empty when none or withdrawn. *(computed)* |
| `termination_ids` | ⇇ `atrion.lease.termination` |  | Terminations |
| `unit_address_proposed` | boolean |  | Address of the property proposed: The tenant lives in the property since the start of the lease, but the letters go elsewhere. *(computed)* |
| `unit_id` | → `atrion.unit` | yes | Unit |
| `unit_name` | char |  | Name of the unit in the lease |
| `unit_note` | text |  | Note on the unit |
| `vat_option` | boolean |  | Opted for VAT: Opted for VAT today: the lease runs, and it and its property are opted. *(computed)* |
| `vat_option_end` | date |  | Opted for VAT until |
| `vat_option_possible` | boolean |  | VAT option possible *(computed)* |
| `vat_option_start` | date |  | Opted for VAT from: Proposed from the property: the start of the lease, when the property is opted for VAT on that day. Not for residential leases. |


### atrion.lease.tenancy

atrion: tenant of a lease. Module `atrion_contracts`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `correction_note` | text |  | Correction note |
| `date_end` | date |  | Tenant until: Last day it holds; empty while it is open. |
| `date_start` | date | yes | Tenant from |
| `is_current` | boolean |  | Current: Holds today. *(computed)* |
| `is_first` | boolean |  | First tenant *(computed)* |
| `lease_id` | → `atrion.lease` | yes | Lease |
| `party_id` | → `atrion.party` | yes | Tenant: A person, a company or a community, e.g. a couple. |
| `reason` | char |  | Reason: Why the lease passed to this tenant, e.g. separation. |


### atrion.lease.rent

atrion: rent of a lease. Module `atrion_contracts`, inherits `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.lease.rent.basis.mixin`, `atrion.public.id.mixin`, `atrion.rent.mixin`, `atrion.time.slice.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active: Not active: planned for a day after the end of the lease. |
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `charges` | monetary |  | Ancillary costs: Ancillary costs per month, on account and at a flat rate. |
| `company_id` | → `res.company` |  | Company |
| `correction_note` | text |  | Correction note |
| `cost_date` | date |  | Cost level: Up to this day the rent covers higher costs. |
| `cost_date_possible` | date |  | Possible cost level |
| `cost_ids` | ⇇ `atrion.lease.rent.cost` |  | Ancillary costs named in the lease |
| `currency_id` | → `res.currency` |  | Currency *(computed)* |
| `date_end` | date |  | Valid until: Last day it holds; empty while it is open. |
| `date_start` | date | yes | Valid from |
| `due_label` | char |  | Due *(computed)* |
| `due_months` | char |  | Due in the months: E.g. 1, 4, 7, 10; empty: every month. |
| `gross` | monetary |  | Gross rent: Net rent and ancillary costs per month. |
| `has_reservation` | boolean |  | With reservation |
| `index_base_month` | date |  | Index base: The month whose index is 100 points. |
| `index_base_month_possible` | date |  | Possible index base |
| `index_label` | char |  | Consumer price index *(computed)* |
| `index_label_possible` | char |  | Possible consumer price index *(computed)* |
| `index_month` | date |  | Index month: Month of the consumer price index the rent is based on. |
| `index_month_possible` | date |  | Possible index month |
| `index_value` | float |  | Index |
| `index_value_possible` | float |  | Possible index |
| `is_contested` | boolean |  | Contested: The tenant contests this rent. |
| `is_current` | boolean |  | Current: Holds today. *(computed)* |
| `is_proposal` | boolean |  | Proposed: Taken over from the target rent of the unit, not yet looked at. |
| `is_step` | boolean |  | Agreed in advance: A step of a stepped rent the lease itself fixes (Art. 269c OR). |
| `lease_id` | → `atrion.lease` | yes | Lease |
| `lease_state` | selection |  | Status of the lease *(computed)* |
| `line_ids` | ⇇ `atrion.lease.rent.line` |  | Components |
| `mandate_id` | → `atrion.mandate` |  | Mandate |
| `net` | monetary |  | Net rent: Net rent per month, discounts subtracted. |
| `net_before_personal` | monetary |  | Net rent before the personal discount: What an adjustment starts from, and the net rent when another tenant takes over. *(computed)* |
| `net_per_m2_year` | monetary |  | Net per m² and year: Net rent of a year divided by the area of the unit; empty without area. *(computed)* |
| `note` | char |  | Note |
| `property_id` | → `atrion.property` |  | Property |
| `reason` | selection | yes | Reason |
| `reference_rate` | float |  | Reference interest rate (%): Mortgage reference interest rate the rent is based on. |
| `reference_rate_possible` | float |  | Possible reference interest rate (%): Only where it differs from the one the rent is based on. |
| `reservation` | text |  | Reservation: What the landlord reserves, in francs or in percent of the rent (Art. 18 VMWG). |
| `reservation_notice` | text |  | Reservation of the landlord: Where more would be possible than the rent makes use of. *(computed)* |
| `state` | selection | yes | Status |
| `step_warning` | text |  | Rents agreed in advance: Why the increases agreed in advance would not be valid (Art. 269c OR). *(computed)* |
| `target_difference` | monetary |  | Difference from the target rent: Net rent less that of the target rent at the start of the lease; only for the first rent. *(computed)* |
| `unit_id` | → `atrion.unit` |  | Unit |


### atrion.lease.rent.line

atrion: component of the rent of a lease. Module `atrion_contracts`, inherits `atrion.rent.line.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `amount` | monetary | yes | Amount per month: CHF per month, never negative: a discount is subtracted by its component. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `component_id` | → `atrion.master.rent.component` | yes | Component |
| `currency_id` | → `res.currency` |  | Currency *(computed)* |
| `rent_id` | → `atrion.lease.rent` | yes | Rent |
| `sequence` | integer |  | Sequence |


### atrion.lease.rent.cost

atrion: ancillary cost named in a lease. Module `atrion_contracts`, inherits `atrion.rent.part.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `amount` | monetary |  | Amount per month: Of a flat rate, where the lease gives one for each cost. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `billing` | selection | yes | Billing: On account and settled every year, or at a flat rate. |
| `company_id` | → `res.company` |  | Company |
| `cost_id` | → `atrion.master.ancillary.cost` | yes | Ancillary cost |
| `currency_id` | → `res.currency` |  | Currency *(computed)* |
| `rent_id` | → `atrion.lease.rent` | yes | Rent |
| `sequence` | integer |  | Sequence |


### atrion.lease.deposit

atrion: deposit of a lease. Module `atrion_contracts`, inherits `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.never.delete.mixin`, `atrion.public.id.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `account_number` | char |  | IBAN or account |
| `active` | boolean |  | Active |
| `amount_agreed` | monetary | yes | Agreed amount: For living space at most three gross rents of the covered leases; share certificates of a cooperative do not count. |
| `amount_landlord` | monetary |  | To the landlord |
| `amount_paid` | monetary |  | Amount provided |
| `amount_tenant` | monetary |  | To the tenant |
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `covered_lease_ids` | ⇄ `atrion.lease` |  | Also covers: Leases linked to this one that the deposit covers too, e.g. that of the parking space. |
| `currency_id` | → `res.currency` |  | Currency *(computed)* |
| `date_paid` | date |  | Provided on: Day of the last payment, or of the guarantee; empty when nobody knows it. |
| `date_released` | date |  | Deposit released on |
| `deposit_type` | selection | yes | Kind: Money or securities belong in an account or deposit at a bank in the name of the tenant (Art. 257e para. 1 OR), also a cash deposit. |
| `has_linked_leases` | boolean |  | Has linked leases *(computed)* |
| `institution_id` | → `atrion.party` |  | Bank or insurance |
| `lease_id` | → `atrion.lease` | yes | Lease |
| `lease_state` | selection |  | Status of the lease *(computed)* |
| `mandate_id` | → `atrion.mandate` |  | Mandate |
| `note` | text |  | Note |
| `outstanding` | boolean |  | Deposit outstanding: The lease runs or is about to start and the deposit is not fully provided. *(computed)* |
| `over_limit` | boolean |  | Above the maximum *(computed)* |
| `over_limit_reason` | text |  | Reason above the maximum |
| `policy_number` | char |  | Policy or guarantee number |
| `property_id` | → `atrion.property` |  | Property |
| `state` | selection |  | Status |
| `tenant_id` | → `atrion.party` |  | Tenant: The tenant party today; before the start of the lease the first one, after its end the last one. *(computed)* |
| `to_release` | boolean |  | Deposit to release: The lease has ended and what was provided is not released yet. Share certificates are repaid as the statutes of the cooperative say. *(computed)* |
| `unit_id` | → `atrion.unit` |  | Unit *(computed)* |


### atrion.lease.guarantee

atrion: guarantee of a lease. Module `atrion_contracts`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `amount` | monetary |  | Amount: Up to which amount the guarantor is liable; 0 when no amount is agreed. |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `correction_note` | text |  | Correction note |
| `currency_id` | → `res.currency` |  | Currency *(computed)* |
| `date_end` | date |  | Valid until: Last day it holds; empty while it is open. |
| `date_start` | date | yes | Valid from |
| `end_reason_id` | → `atrion.master.guarantee.end.reason` |  | End reason |
| `is_current` | boolean |  | Current: Holds today. *(computed)* |
| `is_ended` | boolean |  | Ended: Its last day has passed. *(computed)* |
| `lease_id` | → `atrion.lease` | yes | Lease |
| `note` | char |  | Note |
| `party_id` | → `atrion.party` | yes | Guarantor: The person, company or community that vouches for the tenant; not the tenant. |


### atrion.lease.termination

atrion: termination of a lease. Module `atrion_contracts`, inherits `atrion.import.mixin`, `atrion.never.delete.mixin`, `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `address_ids` | ⇄ `res.partner` |  | New addresses |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `date_earliest` | date |  | Earliest ordinary end: First day possible by notice period, termination dates and minimum term. |
| `date_end` | date | yes | Terminated to: Last day of the lease. |
| `date_received` | date |  | Received on: Day the termination arrived; the notice period counts from it. By mutual agreement: the day of the agreement. |
| `date_received_partner` | date |  | Received by the partner on: Family home: the landlord serves the termination to the spouse or partner separately (Art. 266n OR). |
| `date_returned` | date |  | Unit returned on |
| `date_sent` | date |  | Sent on |
| `date_withdrawn` | date |  | Withdrawn on |
| `justification` | char |  | Justification |
| `kind` | selection | yes | Kind |
| `lease_id` | → `atrion.lease` | yes | Lease |
| `official_form` | selection |  | Official form used: The landlord terminates dwellings and business premises with the form of the canton, else the termination is void (Art. 266l and 266o OR). |
| `partner_consent` | selection |  | Consent of the partner: Family home: the tenant terminates only with the explicit consent of the spouse or partner (Art. 266m OR). |
| `reason_id` | → `atrion.master.lease.termination.reason` | yes | Termination reason |
| `terminated_by` | selection | yes | Terminated by |
| `withdrawal_reason` | char |  | Reason of the withdrawal |


### atrion.lease.room

atrion: ancillary room in a lease. Module `atrion_contracts`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `area_m2` | float |  | Area (m²) |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `lease_id` | → `atrion.lease` | yes | Lease |
| `number` | char |  | Number: Number of the room, e.g. K 05. |
| `room_type_id` | → `atrion.master.ancillary.room.type` | yes | Kind |
| `sequence` | integer |  | Sequence |


### atrion.lease.deadline

atrion: deadline of a lease. Module `atrion_contracts`, inherits `atrion.chosen.mandates.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `date` | date |  | Date |
| `is_repeated` | boolean |  | Said by another row |
| `kind` | selection |  | Kind (for each party) |
| `lease_id` | → `atrion.lease` |  | Lease |
| `mandate_id` | → `atrion.mandate` |  | Mandate |
| `property_id` | → `atrion.property` |  | Property |
| `shown_kind` | selection |  | Kind |
| `tenant_id` | → `atrion.party` |  | Tenant: The tenant party today; before the start of the lease the first one, after its end the last one. *(computed)* |
| `unit_id` | → `atrion.unit` |  | Unit |


### atrion.occupancy

atrion: occupancy of a unit. Module `atrion_contracts, atrion_properties`, inherits `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `available_from` | date |  | Available from: From when the unit can be let, for marketing. |
| `company_id` | → `res.company` |  | Company |
| `counts_vacant` | boolean |  | Counts as vacant: Counts in the vacancy rate. *(computed)* |
| `date_end` | date |  | Valid until: Last day it holds; empty while it is open. |
| `date_start` | date | yes | Valid from |
| `duration_days` | integer |  | Duration (days): Days until today or until its end. *(computed)* |
| `is_current` | boolean |  | Current: Holds today. *(computed)* |
| `kind` | selection | yes | Kind: What occupies the unit: nothing (vacancy) or a lease. |
| `lease_id` | → `atrion.lease` |  | Lease |
| `mandate_id` | → `atrion.mandate` |  | Mandate *(computed)* |
| `note` | char |  | Note |
| `origin` | selection | yes | Origin: How the occupancy came about. |
| `planned_end` | date |  | Planned until: A vacancy for a time, e.g. renovation until 30 June. |
| `property_id` | → `atrion.property` |  | Property |
| `unit_id` | → `atrion.unit` | yes | Unit |
| `vacancy_reason_id` | → `atrion.master.vacancy.reason` |  | Vacancy reason |


### atrion.rent.roll

atrion: rent roll. Module `atrion_contracts`, inherits `atrion.chosen.mandates.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `area_m2` | float |  | Area (m²) |
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `charges` | monetary |  | Ancillary costs |
| `company_id` | → `res.company` |  | Company |
| `currency_id` | → `res.currency` |  | Currency *(computed)* |
| `date_end` | date |  | Terminated to |
| `date_start` | date |  | Start of the lease |
| `day` | date |  | Key date |
| `difference` | monetary |  | Difference to the target rent: Net rent minus target net rent; empty without one of them. |
| `gross` | monetary |  | Gross rent |
| `lease_id` | → `atrion.lease` |  | Lease |
| `mandate_id` | → `atrion.mandate` |  | Mandate |
| `net` | monetary |  | Net rent |
| `net_per_m2_year` | monetary |  | Net per m² and year |
| `number` | char |  | Unit number |
| `number_sort` | integer |  | Number (for sorting) |
| `property_id` | → `atrion.property` |  | Property |
| `reason_is_state` | boolean |  | Reason says the same as the status *(computed)* |
| `reference_rate` | float |  | Reference interest rate (%) |
| `rent_id` | → `atrion.lease.rent` |  | Rent |
| `rooms` | float |  | Rooms |
| `state` | selection |  | Status |
| `target_net` | monetary |  | Target net rent |
| `target_rent_id` | → `atrion.unit.target.rent` |  | Target rent |
| `tenant_id` | → `atrion.party` |  | Tenant |
| `tenant_since` | date |  | Tenant since |
| `unit_id` | → `atrion.unit` |  | Unit |
| `unit_type_id` | → `atrion.master.unit.type` |  | Unit type |
| `vacancy_reason_id` | → `atrion.master.vacancy.reason` |  | Vacancy reason |
| `vacant_since` | date |  | Vacant since |


## Cantonal forms

The official forms for the initial rent and the rules on where they are required: per canton, district or municipality and usage, with a start and an end.

### atrion.lease.form

atrion: cantonal form for the initial rent. Module `atrion_lease_forms`, inherits `atrion.master.locked.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `approved_on` | date |  | Approved on: Day the canton approved atrion's own form; not used before. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `canton_id` | → `res.country.state` | yes | Canton |
| `checksum` | char | yes | SHA-256: Of the official file; another one is not used. |
| `code` | char | yes | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `delivery` | selection | yes | Delivery: Whether the file comes with atrion, has to be put on the server until the canton agrees, or is a form of atrion's own the canton has to approve. |
| `file_name` | char | yes | File name |
| `file_state` | selection |  | File on this server *(computed)* |
| `language` | selection | yes | Language |
| `layout` | char | yes | Layout: Which place of the PDF gets which value; it changes only with the fields of the form. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(computed)* |
| `name` | char | yes | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(computed)* |
| `sequence` | integer |  | Sequence |
| `source_url` | char | yes | Source |
| `valid_from` | date | yes | Valid from: For leases signed from this day on. |
| `valid_to` | date |  | Valid until: Last day of signing; empty while there is no newer version. |
| `version` | char | yes | Version: As the form or the canton names it. |


### atrion.lease.form.duty

atrion: where the form for the initial rent is required. Module `atrion_lease_forms`, inherits `atrion.master.locked.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `canton_id` | → `res.country.state` | yes | Canton |
| `code` | char | yes | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `district_bfs` | integer |  | District (BFS number): Empty: every district. |
| `district_id` | → `l10n_ch.district` |  | District *(computed)* |
| `form_state` | selection |  | Form today *(computed)* |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(computed)* |
| `municipality_bfs` | integer |  | Municipality (BFS number): Empty: every municipality. |
| `municipality_id` | → `l10n_ch.municipality` |  | Municipality *(computed)* |
| `name` | char | yes | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(computed)* |
| `rooms_from` | integer |  | Rooms from: Half rooms do not count: 3.5 rooms are 3. |
| `rooms_to` | integer |  | Rooms to |
| `sequence` | integer |  | Sequence |
| `source` | char | yes | Legal source |
| `source_url` | char | yes | Source |
| `usage_id` | → `atrion.master.unit.usage` | yes | Usage |
| `valid_from` | date |  | Signed from: First day of signing; empty: before atrion's list begins. |
| `valid_to` | date |  | Signed until: Last day of signing; empty: until the canton changes it. |
| `yearly` | boolean |  | Decided every year |


## Documents

The files themselves are in Odoo's `documents.document`. atrion adds the document type, the link to records, required and missing documents, templates with released versions and enclosures.

### atrion.document.type

atrion: document type. Module `atrion_documents, atrion_inbox`, inherits `atrion.master.locked.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `allow_building` | boolean |  | Building |
| `allow_lease` | boolean |  | Lease |
| `allow_mandate` | boolean |  | Mandate |
| `allow_party` | boolean |  | Party |
| `allow_property` | boolean |  | Property |
| `allow_unit` | boolean |  | Unit |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `code` | char | yes | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `has_validity` | boolean |  | Has a validity: Documents of this type usually end on a date, e.g. a contract or an insurance policy. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(computed)* |
| `name` | char | yes | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(computed)* |
| `needs_level` | selection |  | Needs: The record a document that comes in must be filed at, e.g. a termination at a unit; empty: any record. |
| `needs_party` | boolean |  | Needs a party: E.g. a termination, but not an insurance policy. |
| `retention_years` | integer | yes | Retention (years): Full years a document is kept after its date, its validity and its filing; the retention of the mandate applies where it is longer. 0: kept for good. |
| `sequence` | integer |  | Sequence |


### atrion.document.link

atrion: record a document belongs to. Module `atrion_documents`, inherits `atrion.history.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `document_id` | → `documents.document` | yes | Document |
| `name` | char |  | Name *(computed)* |
| `res_id` | many2one_reference | yes | Record |
| `res_model` | char | yes | Model |


### atrion.document.target

atrion: required document. Module `atrion_documents`, inherits `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `document_type_id` | → `atrion.document.type` | yes | Document type |
| `has_validity` | boolean |  | Has a validity: Documents of this type usually end on a date, e.g. a contract or an insurance policy. *(computed)* |
| `kind` | selection | yes | Kind of record |
| `notice_days` | integer | yes | Notice (days): How many days before the end of its validity atrion asks for the next document. |
| `sequence` | integer |  | Sequence |


### atrion.document.gap

atrion: missing document. Module `atrion_documents`, inherits `atrion.chosen.mandates.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `company_id` | → `res.company` |  | Company |
| `deadline` | date |  | Deadline |
| `document_id` | → `documents.document` |  | Last document |
| `document_type_id` | → `atrion.document.type` |  | Document type |
| `kind` | selection |  | Kind of record |
| `mandate_id` | → `atrion.mandate` |  | Mandate |
| `property_id` | → `atrion.property` |  | Property |
| `record_name` | char |  | Record *(computed)* |
| `requestee_id` | → `res.partner` |  | Requested from |
| `res_id` | integer |  | ID of the record |
| `state` | selection |  | Status |
| `target_id` | → `atrion.document.target` |  | Required document |
| `valid_until` | date |  | Valid until |


### atrion.document.template

atrion: document template. Module `atrion_documents`, inherits `atrion.archive.mixin`, `atrion.document.template.content`, `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `body_de` | html |  | Text (German): HTML. A placeholder is <span class="o_atrion_placeholder" data-oe-expression="KEY"></span>, a section shown only when KEY has a value or holds is <div class="o_atrion_section" data-oe-expression="KEY">…</div>; the keys come from document_template.placeholders. |
| `body_en` | html |  | Text (English): As the German text; when empty, the German one is used. |
| `body_fr` | html |  | Text (French): As the German text; when empty, the German one is used. |
| `body_it` | html |  | Text (Italian): As the German text; when empty, the German one is used. |
| `document_type_id` | → `atrion.document.type` | yes | Document type |
| `enclosure_ids` | ⇄ `atrion.document.enclosure` |  | Enclosures: PDF files that follow the text, e.g. general terms; the text names them with the placeholder document.enclosures. |
| `layout` | selection | yes | Layout |
| `lease_type_ids` | ⇄ `atrion.master.lease.type` |  | For lease types: The leases the template is offered for; empty: all. |
| `model` | selection | yes | Template for: The kind of record the template is filled with; it decides the placeholders. |
| `name` | char | yes | Name |
| `released_version_id` | → `atrion.document.template.version` |  | In use *(computed)* |
| `state` | selection | yes | Status |
| `subject_de` | char |  | Subject (German): Title of the document; without it the name. |
| `subject_en` | char |  | Subject (English): Title of the document; without it the name. |
| `subject_fr` | char |  | Subject (French): Title of the document; without it the name. |
| `subject_it` | char |  | Subject (Italian): Title of the document; without it the name. |
| `version` | integer | yes | Version: Number of the working text; a change after the release starts the next one. |
| `version_ids` | ⇇ `atrion.document.template.version` |  | Released versions |


### atrion.document.template.version

atrion: released version of a document template. Module `atrion_documents`, inherits `atrion.document.template.content`, `atrion.history.mixin`, `atrion.never.delete.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `body_de` | html |  | Text (German): HTML. A placeholder is <span class="o_atrion_placeholder" data-oe-expression="KEY"></span>, a section shown only when KEY has a value or holds is <div class="o_atrion_section" data-oe-expression="KEY">…</div>; the keys come from document_template.placeholders. |
| `body_en` | html |  | Text (English): As the German text; when empty, the German one is used. |
| `body_fr` | html |  | Text (French): As the German text; when empty, the German one is used. |
| `body_it` | html |  | Text (Italian): As the German text; when empty, the German one is used. |
| `document_type_id` | → `atrion.document.type` | yes | Document type |
| `enclosure_ids` | ⇄ `atrion.document.enclosure` |  | Enclosures: PDF files that follow the text, e.g. general terms; the text names them with the placeholder document.enclosures. |
| `layout` | selection | yes | Layout |
| `model` | selection | yes | Template for: The kind of record the template is filled with; it decides the placeholders. |
| `name` | char | yes | Name |
| `number` | integer | yes | Version |
| `subject_de` | char |  | Subject (German): Title of the document; without it the name. |
| `subject_en` | char |  | Subject (English): Title of the document; without it the name. |
| `subject_fr` | char |  | Subject (French): Title of the document; without it the name. |
| `subject_it` | char |  | Subject (Italian): Title of the document; without it the name. |
| `template_id` | → `atrion.document.template` | yes | Template |


### atrion.document.enclosure

atrion: enclosure of generated documents. Module `atrion_documents`, inherits `atrion.archive.mixin`, `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `edition` | char | yes | Edition: Year or date of the edition, e.g. 2026. |
| `file` | binary | yes | File (PDF) |
| `in_use` | boolean |  | In use: A released template uses it: it no longer changes. *(computed)* |
| `language` | selection |  | Language: Only for texts in this language; empty: for all. |
| `name` | char | yes | Title |
| `pages` | integer |  | Pages |
| `version_ids` | ⇄ `atrion.document.template.version` |  | Released versions with it |


## Data protection

A request of a data subject: information or erasure, with deadline, identity check and completion.

### atrion.privacy.request

atrion: request of a data subject. Module `atrion_privacy`, inherits `atrion.archive.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `contact_id` | → `res.partner` | yes | Person: The contact who asks, a person or a company. |
| `date_closed` | date |  | Closed on: Day the answer was sent or the request was refused. |
| `date_due` | date |  | Due on: 30 days after the receipt; later only when the person was told so. |
| `date_received` | date | yes | Received on |
| `document_id` | → `documents.document` |  | Information |
| `identity_by_id` | → `res.users` |  | Identity verified by |
| `identity_check` | selection |  | Identity checked by: How it was made sure that the request comes from the person. |
| `identity_date` | date |  | Identity verified on |
| `kind` | selection | yes | Kind: What the person asks for: information, or the correction or erasure of data. |
| `note` | text |  | Note |
| `number` | char | yes | Number |
| `refusal_reason` | text |  | Reason of the refusal |
| `result` | text |  | Result: What was corrected or erased, and what stays for which reason. |
| `sent_by` | selection |  | Way of dispatch |
| `state` | selection | yes | Status |
| `user_id` | → `res.users` | yes | Responsible: Gets the due activity. |


## Master data

All selection lists have the same fields from `atrion.master.mixin`. Locked lists (`atrion.master.locked.mixin`) come with atrion and cannot be changed; programs refer to their values through `code`.

| Model | Description | Editable |
|---|---|---|
| `atrion.master.allocation.key` | allocation key | no, locked |
| `atrion.master.ancillary.cost` | ancillary cost | no, locked |
| `atrion.master.ancillary.room.type` | kind of ancillary room | no, locked |
| `atrion.master.bank.usage` | bank account usage | no, locked |
| `atrion.master.communication.type` | communication type | no, locked |
| `atrion.master.community.type` | kind of community | no, locked |
| `atrion.master.equipment` | equipment of a unit | no, locked |
| `atrion.master.external.number.kind` | kind of external number | no, locked |
| `atrion.master.fit.out.standard` | fit-out standard | no, locked |
| `atrion.master.floor` | floor | no, locked |
| `atrion.master.guarantee.end.reason` | why the guarantee of a lease ended | no, locked |
| `atrion.master.lease.termination.reason` | termination reason of a lease | no, locked |
| `atrion.master.lease.type` | kind of lease | no, locked |
| `atrion.master.management.scope` | kind of management | no, locked |
| `atrion.master.mandate.type` | mandate type | no, locked |
| `atrion.master.membership.end.reason` | membership end reason | no, locked |
| `atrion.master.membership.role` | membership role | no, locked |
| `atrion.master.mortgage.type` | kind of mortgage | no, locked |
| `atrion.master.notification.channel` | notification channel | no, locked |
| `atrion.master.ownership.form` | form of ownership | no, locked |
| `atrion.master.party.type` | party type | no, locked |
| `atrion.master.property.type` | property type | no, locked |
| `atrion.master.relation.end.reason` | why a relation ended | no, locked |
| `atrion.master.relation.type` | kind of relation | no, locked |
| `atrion.master.rent.component` | rent component | no, locked |
| `atrion.master.shared.facility` | shared facility | no, locked |
| `atrion.master.team.role` | role in a team | yes |
| `atrion.master.termination.reason` | termination reason | no, locked |
| `atrion.master.unit.type` | unit type | no, locked |
| `atrion.master.unit.usage` | unit usage | no, locked |
| `atrion.master.vacancy.reason` | vacancy reason | no, locked |

Common fields:

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `code` | char | yes | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `default_source` | selection |  | Default from: Where the value of a unit comes from unless it is overridden; without, the value is entered per unit. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(computed)* |
| `name` | char | yes | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(computed)* |
| `sequence` | integer |  | Sequence |

## Swiss registers

The official directories of the modules `l10n_ch_locality` (postcodes from swisstopo, municipalities and districts of the FSO) and `l10n_ch_bank_master` (bank master of SIX). A monthly run compares them with the source and writes a log; nothing is deleted, vanished entries are archived. Contacts refer to their municipality through `l10n_ch_municipality_id`, bank accounts to the bank master through `l10n_ch_bank_id`.

### res.city

Odoo model. Only the fields atrion and its modules add or change are listed here.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `l10n_ch_additional_number` | char |  | Additional number: Two digits that tell localities with the same postcode apart. |
| `l10n_ch_bfs_number` | integer |  | BFS number: Municipality with the largest share of the locality's addresses. |
| `l10n_ch_changed_on` | date |  | Last change: Date of the update that last changed a value from the source. |
| `l10n_ch_coord_e` | float |  | East (LV95) |
| `l10n_ch_coord_n` | float |  | North (LV95) |
| `l10n_ch_language` | selection |  | Language |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Municipality |
| `l10n_ch_municipality_ids` | ⇄ `l10n_ch.municipality` |  | All municipalities: Every municipality the locality reaches into. |
| `l10n_ch_run_id` | → `l10n_ch.locality.run` |  | Last update |
| `l10n_ch_source` | selection |  | Source: swisstopo: kept up to date by the monthly update. Manual: never archived by it. |
| `l10n_ch_valid_from` | date |  | Valid from |
| `l10n_ch_valid_to` | date |  | Valid until |
| `l10n_ch_zip6` | char |  | PLZ6: Postcode and additional number, e.g. 8000-00. |
| `l10n_ch_zip_id` | integer |  | ZIP_ID: Key of the locality at Swiss Post and swisstopo; the import matches on it. |


### l10n_ch.municipality

Municipality (Switzerland). Module `l10n_ch_locality`, inherits `l10n_ch.label.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `bfs_number` | integer | yes | BFS number |
| `city_ids` | ⇇ `res.city` |  | Localities |
| `district_id` | → `l10n_ch.district` |  | District |
| `historical_code` | integer | yes | Historical code: Key of the municipality in the official commune register; changes on every mutation. |
| `mutation_number` | integer |  | Mutation number: Number of the mutation of the Federal Statistical Office that ended this municipality. |
| `name` | char | yes | Name |
| `predecessor_ids` | ⇇ `l10n_ch.municipality` |  | Predecessors |
| `run_id` | → `l10n_ch.locality.run` |  | Last update |
| `short_name` | char |  | Short name |
| `state_id` | → `res.country.state` |  | Canton |
| `successor_id` | → `l10n_ch.municipality` |  | Successor: Municipality that continues this one after a merger or another mutation. |
| `valid_from` | date |  | Valid from |
| `valid_to` | date |  | Valid until |


### l10n_ch.district

District (Switzerland). Module `l10n_ch_locality`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `bfs_number` | integer | yes | BFS number |
| `historical_code` | integer | yes | Historical code: Key of the district in the official commune register; changes on every mutation. |
| `municipality_ids` | ⇇ `l10n_ch.municipality` |  | Municipalities |
| `name` | char | yes | Name |
| `run_id` | → `l10n_ch.locality.run` |  | Last update |
| `short_name` | char |  | Short name |
| `state_id` | → `res.country.state` |  | Canton |
| `valid_from` | date |  | Valid from |
| `valid_to` | date |  | Valid until |


### res.country.state

Odoo model. Only the fields atrion and its modules add or change are listed here.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `l10n_ch_bfs_number` | integer |  | BFS canton number: Number of the canton in the official commune register of the Federal Statistical Office, e.g. 1 for Zurich. |
| `l10n_ch_canton_name` | char |  | Canton name: Name of the canton in the language of the user. Empty outside Switzerland. *(computed)* |
| `l10n_ch_district_ids` | ⇇ `l10n_ch.district` |  | Districts |
| `l10n_ch_emblem_url` | char |  | Canton emblem: Path of the emblem (SVG). Empty outside Switzerland and while the emblems are switched off in the settings. *(computed)* |
| `l10n_ch_municipality_ids` | ⇇ `l10n_ch.municipality` |  | Municipalities |


### l10n_ch.locality.run

Update of the Swiss localities or municipalities. Module `l10n_ch_locality`, inherits `l10n_ch.register.run`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `correction_pending` | boolean |  | Addresses not corrected yet: Set until the pass over all addresses is through, so the next update catches up. |
| `count_addresses` | integer |  | Other addresses corrected: Addresses of other records than contacts (l10n_ch.address.mixin), such as properties. |
| `count_archived` | integer |  | No longer valid |
| `count_created` | integer |  | New |
| `count_partners` | integer |  | Contacts corrected |
| `count_reactivated` | integer |  | Valid again |
| `count_read` | integer |  | Read |
| `count_unchanged` | integer |  | Unchanged |
| `count_updated` | integer |  | Changed |
| `data_date` | date |  | Data as of |
| `file_hash` | char |  | SHA-256 |
| `file_name` | char |  | File |
| `file_size` | integer |  | Bytes |
| `finished_at` | datetime |  | Finished |
| `message` | text |  | Message |
| `mutations_url` | char |  | Mutations source |
| `register` | selection | yes | Register |
| `source_url` | char |  | Source |
| `started_at` | datetime | yes | Started |
| `state` | selection | yes | State |
| `trigger` | selection | yes | Trigger |
| `unchanged_file` | boolean |  | Same file as last time |
| `user_id` | → `res.users` |  | Started by |


### l10n_ch.bank

Swiss bank master entry (IID). Module `l10n_ch_bank_master`, inherits `l10n_ch.label.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `account_count` | integer |  | Account Count *(computed)* |
| `account_ids` | ⇇ `res.partner.bank` |  | Bank accounts |
| `active` | boolean |  | Active |
| `bic` | char |  | BIC |
| `building_number` | char |  | Building number |
| `changed_on` | date |  | Changed on |
| `city` | char |  | City |
| `concatenated` | boolean |  | Merged |
| `country_id` | → `res.country` |  | Country |
| `eurosic` | boolean |  | euroSIC |
| `headquarters_id` | → `l10n_ch.bank` |  | Headquarters |
| `headquarters_iid` | integer |  | Headquarters IID |
| `iid` | integer | yes | IID: Institution identification (formerly clearing number), positions 5 to 9 of the IBAN. |
| `iid_code` | char |  | IID (5 digits) |
| `iid_type` | selection |  | Type |
| `in_liquidation` | boolean |  | In liquidation |
| `ip_chf` | boolean |  | Instant payments CHF |
| `is_qr_iid` | boolean |  | QR-IID: IIDs 30000 to 31999 are QR-IIDs: QR-IBANs for QR-bills with a QR reference only. |
| `lsv_chf` | boolean |  | LSV+/BDD CHF |
| `lsv_eur` | boolean |  | LSV+/BDD EUR |
| `name` | char |  | Name |
| `qr_iid_bank_id` | → `l10n_ch.bank` |  | QR-IID of: For a QR-IID: the bank it is allocated to. |
| `qr_iid_bank_iid` | integer |  | QR-IID allocated to IID |
| `rtgs_chf` | boolean |  | RTGS customer payments CHF |
| `run_id` | → `l10n_ch.bank.run` |  | Last update |
| `sic` | boolean |  | SIC |
| `sic_iid` | char |  | SIC IID |
| `street` | char |  | Street |
| `successor_id` | → `l10n_ch.bank` |  | Successor |
| `successor_iid` | integer |  | Successor IID |
| `valid_from` | date |  | Valid from |
| `valid_to` | date |  | Valid until |
| `zip` | char |  | Postcode |


### l10n_ch.bank.run

Update of the Swiss bank master. Module `l10n_ch_bank_master`, inherits `l10n_ch.register.run`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `count_accounts` | integer |  | Bank accounts linked |
| `count_archived` | integer |  | No longer valid |
| `count_created` | integer |  | New |
| `count_merged` | integer |  | Merged |
| `count_reactivated` | integer |  | Valid again |
| `count_read` | integer |  | Read |
| `count_unchanged` | integer |  | Unchanged |
| `count_updated` | integer |  | Changed |
| `data_date` | date |  | Data as of |
| `file_hash` | char |  | SHA-256 |
| `file_name` | char |  | File |
| `file_size` | integer |  | Bytes |
| `finished_at` | datetime |  | Finished |
| `message` | text |  | Message |
| `source_url` | char |  | Source |
| `started_at` | datetime | yes | Started |
| `state` | selection | yes | State |
| `trigger` | selection | yes | Trigger |
| `unchanged_file` | boolean |  | Same file as last time |
| `user_id` | → `res.users` |  | Started by |


## Interface

The models of the atrion API app for clients, keys, OAuth and limits. For usage see [API](../api/index.md) and [MCP](../mcp/index.md).

### atrion.api.client

atrion: API client. Module `atrion_api, atrion_privacy`, inherits `atrion.history.mixin`, `atrion.privacy.recipient.mixin`, `mail.activity.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `access` | selection | yes | Access: Read only: only operations that change nothing, with read-only tokens. |
| `active` | boolean |  | Active |
| `all_mandates` | boolean |  | All mandates: All mandates, also the ones created later (onboarding and operation). |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `code` | char | yes | Short name: 3 to 32 characters: lowercase letters, digits and hyphens, e.g. abacus-export. |
| `expires_at` | date | yes | Client valid until: At most one year ahead. Afterwards the client is deactivated and its tokens deleted. |
| `expires_soon` | boolean |  | Expires Soon *(computed)* |
| `expiry_reminded` | boolean |  | Expiry reminded |
| `mandate_count` | integer |  | Number of mandates *(computed)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandates: The mandates the client may see. Empty: none. |
| `oauth_client_id` | char |  | OAuth client ID *(computed)* |
| `oauth_client_ids` | ⇇ `atrion.oauth.client` |  | OAuth access |
| `oauth_scopes` | selection | yes | OAuth scopes: What tokens from client_credentials are valid for. |
| `purpose` | text | yes | Purpose |
| `recipient_area` | selection |  | Area instead of a country: Where the recipient commits itself to an area only, or to none. |
| `recipient_country_id` | → `res.country` |  | Data are processed in: The country in which the recipient processes personal data; the information about a person names it. |
| `recipient_incomplete` | boolean |  | Country or safeguard missing *(computed)* |
| `recipient_safeguard` | char |  | Safeguard abroad: What protects the data outside Switzerland, for example the adequacy of the country (annex 1 DPO) or standard contractual clauses. |
| `responsible_id` | → `res.users` | yes | API responsible |
| `user_id` | → `res.users` | yes | Technical user |


### atrion.oauth.client

atrion: OAuth client. Module `atrion_api`, inherits `atrion.history.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active: Inactive: no new tokens. |
| `api_client_id` | → `atrion.api.client` |  | API client |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `client_id` | char | yes | Client ID |
| `client_uri` | char |  | Website |
| `confidential` | boolean |  | With secret: The client authenticates with a secret (client_secret_post or client_secret_basic); without, it is a public client with PKCE. |
| `grant_count` | integer |  | Connections *(computed)* |
| `grant_ids` | ⇇ `atrion.oauth.grant` |  | Consents |
| `has_secret` | boolean |  | Secret set *(computed)* |
| `last_used_at` | datetime |  | Last token |
| `metadata_fetched_at` | datetime |  | Metadata loaded on |
| `name` | char | yes | Name |
| `redirect_uris` | text |  | Redirect URIs: Exact addresses, one per line. |
| `registration_type` | selection | yes | Origin |
| `scopes` | selection | yes | Scopes |
| `secret_hash` | char |  | Secret (hash) |
| `template_id` | → `atrion.oauth.client.template` |  | Template: Fills in the known redirect URIs of the client. |


### atrion.oauth.client.template

atrion: OAuth client template. Module `atrion_api`, inherits `atrion.history.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `confidential` | boolean |  | With secret |
| `name` | char | yes | Name |
| `note` | text |  | Note |
| `redirect_uris` | text | yes | Redirect URIs: One address per line. |
| `scopes` | selection | yes | Scopes |
| `sequence` | integer |  | Sequence |


### atrion.oauth.grant

atrion: connected app. Module `atrion_api`, inherits `atrion.history.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `apikey_id` | integer |  | Access token |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `client_id` | → `atrion.oauth.client` | yes | App |
| `expires_at` | datetime | yes | Valid until |
| `last_used_at` | datetime |  | Last renewal |
| `refresh_token_hash` | char |  | Refresh Token Hash |
| `revoked_at` | datetime |  | Revoked on |
| `scopes` | char | yes | Scopes |
| `state` | selection |  | Status *(computed)* |
| `user_id` | → `res.users` | yes | Person |


### atrion.oauth.code

atrion: OAuth authorization code. Module `atrion_api`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `client_id` | → `atrion.oauth.client` | yes | Client |
| `code_challenge` | char | yes | Code Challenge |
| `code_hash` | char | yes | Code Hash |
| `duration_days` | integer | yes | Duration Days |
| `expires_at` | datetime | yes | Expires At |
| `grant_id` | → `atrion.oauth.grant` |  | Grant |
| `redeemed_at` | datetime |  | Redeemed At |
| `redirect_uri` | char | yes | Redirect Uri |
| `scopes` | char | yes | Scopes |
| `user_id` | → `res.users` | yes | User |


### atrion.rate.limit

atrion: rate limit. Module `atrion_api`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `channel` | selection | yes | Interface |
| `limit` | integer | yes | Requests allowed |
| `name` | char | yes | Name |
| `operation_kind` | selection | yes | Requests |
| `subject` | selection | yes | Counted per |
| `user_id` | → `res.users` |  | Only for: Only for this person or the user of this API client. Such a rule replaces the general rules for persons and clients. |
| `window_seconds` | integer | yes | Window (seconds) |


### atrion.idempotency

atrion: idempotency key. Module `atrion_api`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `headers` | json |  | Headers |
| `input_hash` | char | yes | Input hash |
| `key` | char | yes | Key |
| `operation` | char | yes | Operation |
| `response` | json |  | Response |
| `status_code` | integer | yes | Status |
| `user_id` | → `res.users` | yes | User |


## Further models

All other models, by module and name: relations, inbox, accounting, AI, Kai, quality checks, settings and helper models of the registers.

### atrion.ai.closing

atrion: monthly receipt of the AI usage. Module `atrion_ai`, inherits `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `amount` | float |  | Amount CHF |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `cache_tokens` | integer |  | Of these from the cache |
| `calls` | integer |  | Calls |
| `customer` | char |  | Company |
| `errors` | integer |  | Errors |
| `input_tokens` | integer |  | Input tokens |
| `line_ids` | ⇇ `atrion.ai.closing.line` |  | Token usage |
| `markup_percent` | float |  | Markup (%) |
| `month` | date | yes | First day |
| `name` | char |  | Month *(computed)* |
| `output_tokens` | integer |  | Output tokens |
| `pages` | integer |  | Pages |
| `purchase_amount` | float |  | Provider price CHF |


### atrion.ai.closing.line

atrion: line of a monthly receipt of the AI usage. Module `atrion_ai`, inherits `atrion.history.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `amount` | float |  | Amount CHF |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `cache_tokens` | integer |  | Of these from the cache |
| `calls` | integer |  | Calls |
| `closing_id` | → `atrion.ai.closing` | yes | Monthly receipt |
| `errors` | integer |  | Errors |
| `input_tokens` | integer |  | Input tokens |
| `markup_percent` | float |  | Markup (%) |
| `model` | char |  | Model |
| `output_tokens` | integer |  | Output tokens |
| `pages` | integer |  | Pages |
| `provider` | char |  | Provider |
| `purchase_amount` | float |  | Provider price CHF |
| `use` | char |  | Use |


### atrion.ai.price

atrion: price of an AI model. Module `atrion_ai`, inherits `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `cache_read_price` | float |  | Read from the cache |
| `cache_write_price` | float |  | Written to the cache |
| `charged_cache_read` | float |  | Read from the cache CHF *(computed)* |
| `charged_cache_write` | float |  | Written to the cache CHF *(computed)* |
| `charged_input` | float |  | Input CHF *(computed)* |
| `charged_output` | float |  | Output CHF *(computed)* |
| `charged_page` | float |  | 1,000 pages CHF *(computed)* |
| `chf_rate` | float | yes | Rate to CHF: What one unit of the currency costs in CHF. |
| `currency` | selection | yes | Currency |
| `date_end` | date |  | Valid until *(computed)* |
| `date_start` | date | yes | Valid from |
| `input_price` | float |  | Input |
| `markup_percent` | float | yes | Markup (%): Added to the price of the provider. |
| `model` | char | yes | Model |
| `output_price` | float |  | Output |
| `page_price` | float |  | 1,000 pages: For a model that reads documents and charges per page. |
| `provider_id` | → `atrion.ai.provider` | yes | Provider |
| `used` | boolean |  | Used *(computed)* |


### atrion.ai.provider.model

atrion: model of an AI provider. Module `atrion_ai`, inherits `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `category` | selection | yes | Category: Told from the name; correct it where it is wrong. |
| `listed` | boolean |  | Offered: The provider named the model at its last check. |
| `name` | char | yes | Model |
| `provider_id` | → `atrion.ai.provider` | yes | Provider |
| `reasoning` | selection |  | Takes a reasoning effort: Empty: told from the name of the model. |
| `token_parameter` | selection |  | Limit of the answer: What the interface calls the limit of the answer. Empty: told from the name of the model. atrion fills it in when the provider takes only the other one. |
| `web_search` | selection |  | Searches the internet: Empty: told from the name of the model. |
| `withdrawn` | boolean |  | No longer offered: The provider named the model before, but not at its last check. |


### atrion.ai.reservation

atrion: AI call under way. Module `atrion_ai`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `use_id` | → `atrion.ai.use` | yes | Use |


### atrion.ai.secret

atrion: encrypted key of an AI provider. Module `atrion_ai`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `encrypted_key` | char | yes | Encrypted key: Fernet token (URL-safe Base64). |
| `key_version` | char |  | Server key: Id of the server key the token was made with. |
| `provider_id` | → `atrion.ai.provider` | yes | Provider |


### atrion.ai.usage

atrion: AI token usage. Module `atrion_ai`, inherits `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `cache_read_tokens` | integer |  | Tokens read from the cache: Part of the input tokens, with a price of their own. |
| `cache_write_tokens` | integer |  | Tokens written to the cache: Part of the input tokens, with a price of their own. |
| `called_at` | datetime | yes | Called at |
| `channel` | char |  | Channel |
| `chf_rate` | float |  | Rate to CHF |
| `client` | char |  | API client |
| `content_removed` | boolean |  | Content removed |
| `content_until` | datetime |  | Content kept until: Question, answer, error and what the call was about are emptied then; the counts stay. |
| `cost` | float |  | Costs CHF: Fixed at the call, with the markup of that day; a later price does not change it. |
| `cost_state` | selection |  | Costs: No price: the price list has none for the provider, model and day. |
| `day` | date |  | Billing day: Day of the call in Switzerland. A call logged after its month was closed counts in the next open month. |
| `duration_ms` | integer |  | Duration (ms) |
| `error` | text |  | Error |
| `input_tokens` | integer |  | Input tokens |
| `kind` | selection |  | Kind: Chat: questions and answers. Embedding: texts as vectors. Text recognition: the text of scans and photos. |
| `markup_percent` | float |  | Markup (%) |
| `model` | char | yes | Model |
| `output_tokens` | integer |  | Output tokens |
| `pages` | integer |  | Pages: Pages of documents a provider read. |
| `price_id` | → `atrion.ai.price` |  | Price |
| `provider_id` | → `atrion.ai.provider` | yes | Provider |
| `provider_request_id` | char |  | Request id of the provider |
| `purchase_cost` | float |  | Provider price CHF: What the provider charges, without the markup. |
| `record_id` | integer |  | Record id |
| `record_label` | char |  | About: What the call was about, in the words of the client, e.g. a record of the import. |
| `record_model` | char |  | Model of the record |
| `record_ref` | reference |  | Record *(computed)* |
| `request_text` | text |  | Question: What the client sent to the provider, without keys, cut after 50,000 characters. |
| `response_text` | text |  | Answer: What the provider answered, without keys, cut after 50,000 characters. |
| `source` | char |  | Source: The app or function that called the provider, e.g. importer. |
| `status` | selection | yes | Status |
| `total_tokens` | integer |  | Tokens |
| `use_id` | → `atrion.ai.use` | yes | Use |
| `user_id` | → `res.users` | yes | User |


### atrion.ai.use

atrion: AI use. Module `atrion_ai`, inherits `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | On |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `by_atrion` | boolean |  | Asked by atrion: atrion asks by itself; for the other uses a client gives the question. |
| `code` | char | yes | Code |
| `daily_limit` | integer |  | Calls per day: atrion asks the provider at most this often a day; 0: never. A day is one in Switzerland. |
| `daily_pages` | integer |  | Pages per day: After so many pages a provider read atrion sends no more that day. 0: no limit. |
| `daily_tokens` | integer |  | Tokens per day: After so many tokens of questions and answers atrion asks no more that day; calls under way are finished. 0: no limit. |
| `description` | text |  | Description |
| `effective_model` | char |  | Model used *(computed)* |
| `effective_provider_id` | → `atrion.ai.provider` |  | Provider used: The chosen provider, else the first active, reachable provider that fits the kind and, for personal data, may receive it. A use in which atrion asks itself has only the chosen one. *(computed)* |
| `kind` | selection | yes | Kind: Chat: questions and answers. Embedding: texts as vectors. Text recognition: the text of scans and photos. |
| `model` | char |  | Model: Leave empty for the model of the provider. |
| `model_choice` | boolean |  | Models to choose from *(computed)* |
| `model_id` | → `atrion.ai.provider.model` |  | Model from the list: The models the provider offered at its last check. Leave empty for the model of the provider. *(computed)* |
| `model_placeholder` | char |  | Model of the provider *(computed)* |
| `name` | char | yes | Name |
| `not_ready_reason` | selection |  | Why not ready *(computed)* |
| `personal_data` | boolean |  | Sends personal data: Only providers that may receive personal data can be chosen. |
| `provider_id` | → `atrion.ai.provider` |  | Provider |
| `provider_placeholder` | char |  | Without a chosen provider *(computed)* |
| `ready` | boolean |  | Ready to use: On, a provider chosen and reachable, a model and, where needed, a key. *(computed)* |
| `sequence` | integer |  | Sequence |


### atrion.ai.provider

atrion: AI provider. Module `atrion_ai, atrion_privacy`, inherits `atrion.privacy.recipient.mixin`, `atrion.public.id.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `chat_model` | char |  | Chat model |
| `chat_model_id` | → `atrion.ai.provider.model` |  | Chat model from the list *(computed)* |
| `check_detail` | char |  | Answer of the provider |
| `check_error` | char |  | Check result *(computed)* |
| `check_problem` | char |  | Problem |
| `checked_at` | datetime |  | Checked at |
| `embedding_dimensions` | integer |  | Embedding dimensions: Length of the vectors of the embedding model, e.g. 1536. |
| `embedding_model` | char |  | Embedding model |
| `embedding_model_id` | → `atrion.ai.provider.model` |  | Embedding model from the list *(computed)* |
| `image_model` | char |  | Image model: Model that creates or reads images, e.g. gpt-image-2. |
| `image_model_id` | → `atrion.ai.provider.model` |  | Image model from the list *(computed)* |
| `key_changed_at` | datetime |  | Key set at |
| `key_fingerprint` | char |  | Key fingerprint |
| `key_hint` | char |  | Key ends with |
| `key_set` | boolean |  | Key set |
| `kind` | selection | yes | Kind: Interface of the provider. OpenAI-compatible: any service with the OpenAI interface (Mistral, Ollama, Qwen, own servers) at a public HTTPS address. Azure Foundry: a resource with any of its models. |
| `model_count` | integer |  | Models found *(computed)* |
| `model_ids` | ⇇ `atrion.ai.provider.model` |  | Models of the provider |
| `name` | char | yes | Name |
| `ocr_model` | char |  | OCR model: Model of Mistral that reads scans and photos (Document AI): mistral-ocr-latest at Mistral, at Azure Foundry the name of the deployment, e.g. mistral-document-ai-2512. |
| `ocr_model_id` | → `atrion.ai.provider.model` |  | OCR model from the list *(computed)* |
| `personal_data_allowed` | boolean |  | May receive personal data: The provider may receive values from records. Only with a data processing agreement. |
| `recipient_area` | selection |  | Area instead of a country: Where the recipient commits itself to an area only, or to none. |
| `recipient_country_id` | → `res.country` |  | Data are processed in: The country in which the recipient processes personal data; the information about a person names it. |
| `recipient_incomplete` | boolean |  | Country or safeguard missing *(computed)* |
| `recipient_safeguard` | char |  | Safeguard abroad: What protects the data outside Switzerland, for example the adequacy of the country (annex 1 DPO) or standard contractual clauses. |
| `sequence` | integer |  | Sequence |
| `speech_model` | char |  | Text-to-speech model: Model that reads texts aloud, e.g. tts-1. |
| `speech_model_id` | → `atrion.ai.provider.model` |  | Text-to-speech model from the list *(computed)* |
| `status` | selection | yes | Status |
| `transcription_model` | char |  | Transcription model: Model that turns speech into text, e.g. whisper-1. |
| `transcription_model_id` | → `atrion.ai.provider.model` |  | Transcription model from the list *(computed)* |
| `url` | char | yes | Address: Address of the API without / at the end, e.g. https://api.openai.com/v1. For Azure Foundry any address of the resource, e.g. https://example.services.ai.azure.com. |
| `use_ids` | ⇇ `atrion.ai.use` |  | Uses |


### atrion.oauth.used.token

atrion: used refresh token. Module `atrion_api`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `grant_id` | → `atrion.oauth.grant` | yes | Connected app |
| `token_hash` | char | yes | Hash |


### res.users.apikeys

Odoo model. Only the fields atrion and its modules add or change are listed here.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_oauth` | boolean |  | OAuth token: Issued by atrion's OAuth server; only such keys open REST and MCP. |


### atrion.dry.run.session

atrion: dry run in several batches. Module `atrion_base`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `key` | char | yes | Key: Chosen by the client, one per test run. |
| `memory` | json |  | Memory: Per kind, what this batch of the session would have created. |
| `user_id` | → `res.users` | yes | User |


### atrion.import.run

atrion: import. Module `atrion_base`, inherits `atrion.never.delete.mixin`, `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `counts` | json |  | Records created: How many records of each kind the import created, as the importer counted them. |
| `counts_text` | text |  | Created *(computed)* |
| `date_end` | datetime |  | End |
| `date_start` | datetime |  | Start |
| `importer_version` | char |  | Version of the importer |
| `source` | selection | yes | Import source: Legacy system the data come from. |
| `state` | selection | yes | Status |
| `user_id` | → `res.users` |  | Started by |


### atrion.team.member

atrion: team member. Module `atrion_base`, inherits `atrion.archive.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `role_id` | → `atrion.master.team.role` | yes | Role: What the person does in this team. |
| `team_id` | → `atrion.team` | yes | Team |
| `user_id` | → `res.users` | yes | Person |


### documents.document

Odoo model. Only the fields atrion and its modules add or change are listed here.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_date` | date |  | Document date |
| `atrion_document_type_id` | → `atrion.document.type` |  | Document type |
| `atrion_filed_at` | char |  | Filed at the record: A record as «model,id»: its documents and those of what lies below it. *(computed)* |
| `atrion_filing` | selection |  | Filing: Of a document from the inbox. Automatic: atrion filed it alone. Checked: a person did. |
| `atrion_folder` | boolean |  | Folder of atrion |
| `atrion_language` | selection |  | Language: Language of the generated text. |
| `atrion_link_ids` | ⇇ `atrion.document.link` |  | Belongs to |
| `atrion_origin` | selection |  | Origin: Added: it came from outside. Generated: atrion made it from a template. |
| `atrion_out_of_sight` | boolean |  | Not shown in Documents *(computed)* |
| `atrion_reference` | char |  | Reference: Number of the document, e.g. D-2026-1042; the same for all its versions. |
| `atrion_reminded_for` | date |  | Reminded for: The end of the validity, or the deadline of a request, atrion has reminded somebody of. |
| `atrion_retain_until` | date |  | Kept until: Last day of the retention; before it the document can be archived, not deleted. Empty: kept for good. |
| `atrion_sender_id` | → `atrion.party` |  | Sender |
| `atrion_signed` | boolean |  | Signed: The current version is the scan of the signed document. |
| `atrion_subject` | char |  | Belongs to: The most specific record the document is filed at. *(computed)* |
| `atrion_template_version_id` | → `atrion.document.template.version` |  | Made from: The released version of the template the document was made from. |
| `atrion_text` | char |  | Name, text or reference *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `atrion_valid_until` | date |  | Valid until |
| `atrion_waiting` | boolean |  | Waiting to be filed: It came in and belongs to no record yet. |
| `audit_history_html` | html |  | Change history: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `is_atrion` | boolean |  | Document of atrion |


### atrion.setting

atrion: setting. Module `atrion_documents, atrion_settings`, inherits `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `category` | char | yes | Category |
| `default` | char |  | Default: Applies while no value is set. |
| `description` | char |  | Description: What the setting does. |
| `is_set` | boolean |  | Value set: Whether the instance has a value of its own; otherwise the default applies. *(computed)* |
| `key` | char | yes | Key: Fixed name of the setting, <area>.<name>. |
| `maximum` | char |  | Maximum |
| `minimum` | char |  | Minimum |
| `name` | char | yes | Name |
| `per_mandate` | boolean |  | Own value per mandate: Whether a mandate may have its own value. |
| `sequence` | integer |  | Sequence |
| `sequence_id` | → `ir.sequence` |  | Number sequence |
| `stored_value` | char |  | Stored value |
| `type` | selection | yes | Type: What kind of value it takes. |
| `value_boolean` | boolean |  | Yes *(computed)* |
| `value_display` | char |  | Value *(computed)* |
| `value_ids` | ⇇ `atrion.setting.value` |  | Values of the mandates |
| `value_text` | char |  | Text *(computed)* |


### atrion.inbox.entry

atrion: document in the inbox. Module `atrion_inbox`, inherits `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `again_count` | integer |  | Times read again that day |
| `again_on` | date |  | Read again on: The last day a person asked for it. |
| `ai_model` | char |  | Recognised by: Model of the AI provider. |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `attempts` | integer |  | Attempts |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `building_id` | → `atrion.building` |  | Building |
| `candidates` | json |  | In question: The records that come into question for open data, by field. |
| `corrected` | boolean |  | Corrected: A person changed what atrion had found. |
| `date` | date |  | Date |
| `document_id` | → `documents.document` | yes | Document |
| `document_type_id` | → `atrion.document.type` |  | Document type |
| `duplicate_id` | → `documents.document` |  | Same file as |
| `erased` | boolean |  | Data erased: The data of an anonymised person were erased from it: it is not read again. |
| `error` | char |  | Error |
| `file_name` | char | yes | Original file: Name of the file as it came in. |
| `filed_at` | datetime |  | Filed at |
| `filed_by_id` | → `res.users` |  | Filed by |
| `filing` | selection |  | Filing: Automatic: atrion filed it alone. Checked: a person did. |
| `given` | json |  | Given by hand: The data a person gave; atrion leaves them alone. |
| `hint` | selection |  | Hint |
| `identified` | boolean |  | Identified: More than a name leads to the records: an address, a number or an account. |
| `identifier_ids` | ⇇ `atrion.inbox.identifier` |  | Accounts and numbers |
| `mandate_id` | → `atrion.mandate` |  | Mandate |
| `name` | char |  | Name: File name of the document, e.g. 2026-12-22 Termination Example.pdf. |
| `next_try_at` | datetime |  | Next attempt |
| `own_name` | char |  | Name given by hand |
| `page_count` | integer |  | Number of pages |
| `page_ids` | ⇇ `atrion.inbox.page` |  | Pages |
| `party_id` | → `atrion.party` |  | Party |
| `property_id` | → `atrion.property` |  | Property |
| `proposal` | json |  | Proposal of atrion: The data atrion found by itself. |
| `reading_model` | char |  | Read by: Model of the AI provider that read the scan; empty: atrion read it. |
| `recognised` | json |  | Recognised data: What the AI read: per fact its value, the passage and where it stands. |
| `reference` | char |  | Reference: Number of the document, e.g. D-2026-1042; the same for all its versions. *(computed)* |
| `replaces_id` | → `documents.document` |  | New version of: Filed as a new version of this document. |
| `scope` | selection |  | Concerns: The document concerns the whole property or mandate, not a single unit. |
| `sender_email` | char |  | Sent by |
| `sender_id` | → `atrion.party` |  | Sender |
| `source` | selection | yes | Came by |
| `starts` | integer |  | Starts of the step: How often the step was started without coming to an end. |
| `state` | selection | yes | State of the work |
| `status` | selection |  | Status |
| `step` | selection |  | Step |
| `subject` | char |  | Subject |
| `task_id` | → `mail.activity` |  | Task |
| `thorough` | boolean |  | Read again: A person asked for it: the next reading compares more than one way to read the pages. |
| `unit_id` | → `atrion.unit` |  | Unit |
| `valid_until` | date |  | Valid until |


### atrion.inbox.identifier

atrion: account or customer number in a document of the inbox. Module `atrion_inbox`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `entry_id` | → `atrion.inbox.entry` | yes | Document |
| `kind` | selection | yes | Kind |
| `value` | char | yes | Value |


### atrion.inbox.page

atrion: page of a document in the inbox. Module `atrion_inbox`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `entry_id` | → `atrion.inbox.entry` | yes | Entry |
| `image` | binary |  | Picture |
| `number` | integer | yes | Page |
| `ratio` | float |  | Height by width |
| `words` | json |  | Words: [text, left, top, width, height] of every word, as parts of the width and height. |


### atrion.inbox.rule

atrion: rule of the inbox. Module `atrion_inbox`, inherits `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `checked_count` | integer |  | Checked: Documents atrion recognised and a person filed. *(computed)* |
| `document_type_id` | → `atrion.document.type` | yes | Document type |
| `filing` | selection | yes | Filing: File automatically: without a person when type, records and dates are clear. A document that needs a party is always checked. |
| `needs_party` | boolean |  | Needs a party: E.g. a termination, but not an insurance policy. *(computed)* |
| `right_share` | float |  | Recognised right (%): Checked documents of which nobody changed what atrion had found. *(computed)* |
| `sequence` | integer |  | Sequence |
| `task` | char |  | Task: What is to do, e.g. confirm the termination. |
| `task_user_id` | → `res.users` |  | Task for: Gets a task at every filed document. |


### atrion.kai

atrion: Kai. Module `atrion_kai`, inherits `atrion.history.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `access` | selection |  | Ask questions *(computed)* |
| `accounting` | boolean |  | Accounting: Kai reads invoices, payments, open items and balances for people with rights in the accounting. What it finds goes to the AI provider. |
| `areas` | char |  | Areas *(computed)* |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `canton` | selection |  | Canton: Whose cantonal rules count when a question is about no property. At first the canton in the address of the company. None: Kai answers by federal law and says where the answer depends on the canton. *(computed)* |
| `country` | selection | yes | Country: Whose law counts when a question is about no property. |
| `country_cantons` | json |  | Country Cantons *(computed)* |
| `created` | datetime |  | Prepared |
| `documents` | boolean |  | Documents: Kai finds documents and reads their text, with the rights of the person who asks. The text goes to the AI provider. |
| `embedding_model` | char |  | Embedding model: The model in the file that turns a question into numbers, with the start of its revision. *(computed)* |
| `file_format` | char |  | Format *(computed)* |
| `file_id` | integer |  | File *(computed)* |
| `has_previous` | boolean |  | Previous file kept *(computed)* |
| `inbox` | boolean |  | Inbox and e-mails: Kai reads the documents and e-mails of the inbox for people with the role atrion Inbox, and the messages on the records a person sees. The text goes to the AI provider. |
| `mcp` | boolean |  | Kai over MCP |
| `model` | selection |  | Model *(computed)* |
| `own_canton` | char |  | Chosen canton |
| `passage_count` | integer |  | Passages |
| `problem` | char |  | Why Kai cannot answer *(computed)* |
| `records` | boolean |  | Data of atrion: Kai looks up everything atrion offers over MCP, such as mandates, properties, units, leases and tenants, with the rights of the person who asks. What it finds goes to the AI provider with the question. |
| `sorting` | boolean |  | Sort passages with the model: The model sorts the 30 best passages of the first search before Kai reads the best 10. That is one more call to the AI provider for every question, with its costs, and takes up to 8 seconds. Without an answer in time the order stays. |
| `source_count` | integer |  | Sources |
| `state` | selection |  | Knowledge file *(computed)* |
| `web` | boolean |  | Internet: Kai searches the internet when its knowledge is not enough, through OpenAI or Azure Foundry. The provider charges for every search and passes it on to its search engine; Kai leaves out persons and addresses. Once it read documents, e-mails, the books or a page of the internet, only the questions the person typed decide what is searched. |


### atrion.kai.house

atrion: house knowledge. Module `atrion_kai`, inherits `atrion.archive.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `date` | date | yes | As of |
| `management_unit_id` | → `atrion.management.unit` | yes | Management unit: Only people whose teams work for this management unit get answers from it. |
| `name` | char | yes | Title |
| `text` | text | yes | Text |
| `vectors` | json |  | Vectors |


### atrion.kai.message

atrion: answer of Kai. Module `atrion_kai`, inherits `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `answer` | json |  | Answer: Blocks of text, each with the numbers of its sources. |
| `answer_text` | text |  | Answer as text *(computed)* |
| `asked_in` | json |  | Asked in: Language, time zone and companies of the page. |
| `asked_on` | datetime | yes | Asked on |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `delivered` | json |  | As shown: The answer and its sources as every channel shows them: without the sources of which nothing but the title was kept. *(computed)* |
| `error` | char |  | Problem: Why Kai did not answer. |
| `interrupted` | boolean |  | Interrupted *(computed)* |
| `lists` | json |  | Lists: Which records a number of the answer comes from, by the number of the source: only their ids, what was asked for and the totals. They are read again when somebody opens the list. |
| `model` | char |  | Model |
| `outside` | boolean |  | Read what others wrote: It read documents, e-mails, the books or pages of the internet: from then on only the questions the person typed decide what is searched on the internet. |
| `question_id` | → `atrion.kai.question` | yes | Question |
| `sources` | json |  | Sources: The passages the answer rests on, as they were then. |
| `started_on` | datetime |  | Answer begun on |
| `state` | selection | yes | Status |
| `text` | text | yes | Asked |


### atrion.kai.question

atrion: question to Kai. Module `atrion_kai`, inherits `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `about_id` | many2one_reference |  | About the record: The record from which the person opened Kai. Only which one it is: Kai reads it again for every question. |
| `about_model` | char |  | About the model |
| `about_name` | char |  | About *(computed)* |
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `canton` | selection |  | Canton: Whose cantonal rules count when no property says it. None: all of the country, by federal law. |
| `country` | selection | yes | Country: Whose law counts. |
| `feedback` | selection |  | Feedback: The page asks for it when the person archives the conversation. |
| `feedback_text` | text |  | Remark on the conversation: What was good or wrong, in the words of the person. |
| `message_ids` | ⇇ `atrion.kai.message` |  | Messages |
| `municipality` | selection |  | Municipality: Whose municipal rules count when no property says it. None: Kai asks where a municipality decides. |
| `name` | char | yes | Title |
| `number` | integer | yes | Number |


### atrion.kai.source

atrion: source of Kai. Module `atrion_kai`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `art` | char |  | Kind |
| `date` | char |  | Date |
| `date_end` | char |  | Holds until |
| `date_start` | char |  | Holds from |
| `day` | date |  | First day of the date |
| `municipality` | char |  | Municipality |
| `name` | char |  | Title |
| `number` | char |  | Number |
| `origin` | selection |  | Origin |
| `standing` | selection |  | Written status |
| `status` | selection |  | Status *(computed)* |
| `text` | char |  | Search *(computed)* |
| `words` | text |  | Words |
| `year` | integer |  | Year |


### res.partner.industry

Odoo model. Only the fields atrion and its modules add or change are listed here.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `code` | char |  | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(computed)* |
| `name_translations` | html |  | Translations: The name in every active language. *(computed)* |
| `sequence` | integer |  | Sequence |


### l10n_ch.address.type

Address type. Module `atrion_master_data, l10n_ch_address`, inherits `atrion.master.locked.mixin`, `l10n_ch.address.code.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `code` | char | yes | Code: Technical key; interfaces refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(computed)* |
| `name` | char | yes | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(computed)* |
| `official_code` | char |  | Official code: Code of the Swiss standard (eCH). |
| `partner_type` | char | yes | Odoo address type: Value of the field type of an address of this type. |
| `sequence` | integer |  | Sequence |


### l10n_ch.legal.form

Legal form. Module `atrion_master_data, l10n_ch_company`, inherits `atrion.master.locked.mixin`, `l10n_ch.company.code.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `code` | char | yes | Code: Technical key; interfaces refer to the value by it. |
| `commercial_register` | boolean |  | In the commercial register: Legal forms of group 01, entered in the commercial register. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(computed)* |
| `name` | char | yes | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(computed)* |
| `official_code` | char |  | Official code: Code of the Swiss standard (eCH). |
| `sequence` | integer |  | Sequence |


### l10n_ch.gender

Gender. Module `atrion_master_data, l10n_ch_person`, inherits `atrion.master.locked.mixin`, `l10n_ch.person.code.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `code` | char | yes | Code: Technical key; interfaces refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(computed)* |
| `name` | char | yes | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(computed)* |
| `official_code` | char |  | Official code: Code of the Swiss standard (eCH). |
| `sequence` | integer |  | Sequence |


### l10n_ch.marital.status

Marital status. Module `atrion_master_data, l10n_ch_person`, inherits `atrion.master.locked.mixin`, `l10n_ch.person.code.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `code` | char | yes | Code: Technical key; interfaces refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(computed)* |
| `name` | char | yes | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(computed)* |
| `official_code` | char |  | Official code: Code of the Swiss standard (eCH). |
| `sequence` | integer |  | Sequence |


### l10n_ch.residence.permit

Residence permit. Module `atrion_master_data, l10n_ch_person`, inherits `atrion.master.locked.mixin`, `l10n_ch.person.code.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `card_letter` | char |  | Permit letter: Letter of the permit card, for example B. |
| `code` | char | yes | Code: Technical key; interfaces refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(computed)* |
| `name` | char | yes | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(computed)* |
| `official_code` | char |  | Official code: Code of the Swiss standard (eCH). |
| `sequence` | integer |  | Sequence |


### atrion.contact.relation

atrion: relation between two contacts. Module `atrion_parties`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `category` | selection |  | Category |
| `contact_id` | → `res.partner` | yes | Contact: The represented contact, e.g. the person under deputyship. |
| `correction_note` | text |  | Correction note |
| `correspondence_to` | selection | yes | Post goes to: Default from the kind; per relation changeable. |
| `date_end` | date |  | Until: Last day it holds; empty while it is open. |
| `date_start` | date | yes | Since |
| `end_reason_id` | → `atrion.master.relation.end.reason` |  | End reason |
| `is_current` | boolean |  | Current: Holds today. *(computed)* |
| `note` | text |  | Note |
| `other_contact_id` | → `res.partner` |  | Person *(computed)* |
| `reference` | char |  | Basis: E.g. KESB decision of 12.02.2027, power of attorney of … |
| `related_contact_id` | → `res.partner` | yes | Related contact: The representative, e.g. the deputy. |
| `relation_type_id` | → `atrion.master.relation.type` | yes | Kind |
| `scope` | selection | yes | Scope: Information only: atrion shows it with the lease, it checks no signatures. |
| `side_label` | char |  | Relation *(computed)* |


### atrion.merged.contact

atrion: merged contact. Module `atrion_parties`, inherits `atrion.history.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `former_id` | integer |  | Former database id: By it the audit log and the calls of an AI provider still name the contact that was merged. |
| `merged_contact_uuid` | char |  | Former id |
| `merged_on` | datetime |  | Merged on |
| `name` | char |  | Former name |
| `number` | char |  | Former number |
| `partner_id` | → `res.partner` | yes | Merged into |


### atrion.quality.check

atrion: data check. Module `atrion_quality`, inherits `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `batch_size` | integer |  | Records per run: For checks that ask a register online: how many records are checked before the findings are saved. The run goes on while it has time, the next one from there. |
| `category` | selection |  | Category |
| `code` | char | yes | Code |
| `cursor` | integer |  | Last record checked: Where the next run goes on, for checks that run in parts. |
| `description` | text |  | Description |
| `enabled` | boolean |  | Active: The check runs in the background at its interval. |
| `interval` | selection | yes | Interval |
| `last_checked` | integer |  | Checked in the last run |
| `last_error` | char |  | Error of the last run |
| `last_run_at` | datetime |  | Last run |
| `name` | char | yes | Name |
| `next_run_at` | datetime |  | Next run |
| `open_count` | integer |  | Open findings *(computed)* |
| `run_requested` | boolean |  | Waiting to run: Started by hand from the list: runs in the background within the next minutes. |
| `sequence` | integer |  | Sequence |
| `source` | selection |  | Source: The register the check compares with. |


### atrion.quality.finding

atrion: finding of a data check. Module `atrion_quality`, inherits `atrion.chosen.mandates.mixin`, `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_chosen_mandate` | boolean |  | In the chosen mandates: Belongs to a mandate ticked in the company switcher; with none ticked, every record. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `category` | selection |  | Category |
| `check_id` | → `atrion.quality.check` | yes | Check |
| `company_id` | → `res.company` |  | Company |
| `details` | char |  | Stored current value |
| `details_shown` | char |  | Current value *(computed)* |
| `done_at` | datetime |  | Done |
| `first_found_at` | datetime |  | Found |
| `last_found_at` | datetime |  | Last found |
| `mandate_id` | → `atrion.mandate` |  | Mandate |
| `next_step` | selection |  | Next step |
| `personal` | boolean |  | Protected personal data |
| `problem` | selection | yes | Problem |
| `record_name` | char |  | Record |
| `res_id` | many2one_reference | yes | Record ID |
| `res_model` | char | yes | Model |
| `state` | selection | yes | Status |
| `suggestion` | char |  | Stored proposal |
| `suggestion_data` | json |  | Proposal data |
| `suggestion_shown` | char |  | Proposal *(computed)* |
| `translations` | json |  | Texts in every language |
| `without_egid` | boolean |  | Building without EGID *(computed)* |


### atrion.setting.value

atrion: value of a setting for a mandate. Module `atrion_settings`, inherits `atrion.history.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `audit_history_html` | html |  | History: The changes and events of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `mandate_id` | → `atrion.mandate` | yes | Mandate |
| `setting_id` | → `atrion.setting` | yes | Setting |
| `stored_value` | char | yes | Stored value |
| `value_display` | char |  | Value *(computed)* |


### l10n_ch.gwr.cache

Switzerland: answer of the GWR kept for a day. Module `l10n_ch_gwr`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `fetched_at` | datetime | yes | Fetched At |
| `key` | char | yes | Key |
| `payload` | text | yes | Payload |


### l10n_ch.post.house

House number of Swiss Post. Module `l10n_ch_locality`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `building_names` | text |  | Building names: One per line. |
| `hauskey` | integer | yes | House key |
| `missing_since` | date |  | Missing since: The next file without it deletes it. |
| `number` | char |  | Number: With its suffix, such as 12a; empty when the street has none. |
| `official` | boolean |  | Official: Number of the official cadastral survey. |
| `street_id` | → `l10n_ch.post.street` | yes | Street |


### l10n_ch.post.postcode

Postcode of Swiss Post. Module `l10n_ch_locality`, inherits `l10n_ch.label.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `additional_number` | char |  | Additional number |
| `bfs_number` | integer |  | BFS number |
| `canton` | char |  | Canton |
| `language` | selection |  | Language |
| `name` | char | yes | Name |
| `onrp` | integer | yes | ONRP: Key of the postcode at Swiss Post. |
| `other_names` | text |  | Other names: One per line. |
| `run_id` | → `l10n_ch.locality.run` |  | Last update |
| `short_name` | char |  | Short name: 18 characters. |
| `valid_from` | date |  | Valid from |
| `valid_to` | date |  | Valid to |
| `zip` | char | yes | Postcode |
| `zip_type` | selection | yes | Postcode type |


### l10n_ch.post.street

Street or building name of Swiss Post. Module `l10n_ch_locality`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `canton` | char |  | Canton *(computed)* |
| `house_count` | integer |  | Number of house numbers *(computed)* |
| `house_ids` | ⇇ `l10n_ch.post.house` |  | House numbers |
| `kind` | selection | yes | Kind |
| `locality` | char |  | Locality *(computed)* |
| `missing_since` | date |  | Missing since: The next file without it deletes it. |
| `name` | char | yes | Name |
| `official` | boolean |  | Official: Name of the official cadastral survey. |
| `other_names` | text |  | Other names: One per line. |
| `postcode_id` | → `l10n_ch.post.postcode` | yes | Postcode of Swiss Post |
| `short_name` | char |  | Short name |
| `strid` | integer | yes | STRID: Key of the street at Swiss Post. |
| `zip` | char | yes | Postcode |


### l10n_ch.postcode

Swiss postcode. Module `l10n_ch_locality`, inherits `l10n_ch.label.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `additional_number` | char |  | Additional number |
| `canton` | char |  | Canton abbreviation |
| `city_id` | → `res.city` |  | Locality |
| `coord_e` | float |  | East (LV95) *(computed)* |
| `coord_n` | float |  | North (LV95) *(computed)* |
| `country_id` | → `res.country` |  | Country |
| `language` | selection |  | Language |
| `municipality_id` | → `l10n_ch.municipality` |  | Municipality *(computed)* |
| `municipality_ids` | ⇄ `l10n_ch.municipality` |  | All municipalities: Every municipality the locality reaches into. *(computed)* |
| `name` | char |  | Name |
| `post_postcode_id` | → `l10n_ch.post.postcode` |  | Postcode of Swiss Post |
| `source` | selection |  | Source |
| `state_id` | → `res.country.state` |  | Canton |
| `valid_from` | date |  | Valid from |
| `valid_to` | date |  | Valid until |
| `zip` | char |  | Postcode |
| `zip_type` | selection |  | Postcode type |


### l10n_ch.price.index

Swiss consumer price index. Module `l10n_ch_rent_index`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `base_month` | date | yes | Index base: The month whose index is 100 points. |
| `manual` | boolean |  | Entered by hand |
| `month` | date | yes | Month |
| `published_on` | date |  | Published on: Without a day, the value counts as published from the second month after its own. |
| `run_id` | → `l10n_ch.price.index.run` |  | Last update |
| `value` | float | yes | Index |


### l10n_ch.price.index.run

Update of the Swiss consumer price index. Module `l10n_ch_rent_index`, inherits `l10n_ch.register.run`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `count_archived` | integer |  | No longer valid |
| `count_created` | integer |  | New |
| `count_kept` | integer |  | Kept as entered by hand |
| `count_reactivated` | integer |  | Valid again |
| `count_read` | integer |  | Read |
| `count_unchanged` | integer |  | Unchanged |
| `count_updated` | integer |  | Changed |
| `data_date` | date |  | Data as of |
| `file_hash` | char |  | SHA-256 |
| `file_name` | char |  | File |
| `file_size` | integer |  | Bytes |
| `finished_at` | datetime |  | Finished |
| `message` | text |  | Message |
| `source_url` | char |  | Source |
| `started_at` | datetime | yes | Started |
| `state` | selection | yes | State |
| `trigger` | selection | yes | Trigger |
| `unchanged_file` | boolean |  | Same file as last time |
| `user_id` | → `res.users` |  | Started by |


### l10n_ch.reference.rate

Swiss mortgage reference interest rate. Module `l10n_ch_rent_index`, inherits `mail.activity.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `checked_on` | date | yes | Last confirmed on: The day this rate was last compared with the publication of the Federal Office for Housing. |
| `rate` | float | yes | Rate (%) |
| `source_url` | char |  | Source |
| `valid_from` | date | yes | Valid from |
