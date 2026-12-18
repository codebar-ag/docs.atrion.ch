---
description: "The atrion data model: mandates, parties, contacts, master data and interface with all fields, generated from the code."
---

<!-- Erzeugt von scripts/gen_datenmodell.py aus docs/entwickler/datenmodell.json, bitte nicht von Hand ändern. -->

# Data model

The models atrion adds to Odoo, with all their own fields. Fields of Odoo itself are not listed here. How atrion builds on Odoo is described under [atrion and Odoo](aufbau.md).

## Overview

The most important references (`many2one`). Mandate is `atrion.mandate`, party `atrion.party`, membership `atrion.party.membership`, contact `res.partner`, company `res.company`, management unit `atrion.management.unit`. A mandate has either a contact or a party as its legal owner.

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
    Mandate }o--o| Team : "team"
```

**Import keys.** Every business model inherits `atrion.import.mixin` with `import_source`, `import_internal_key`, `import_reference`, `import_date` and `import_run_id`. On `res.partner` and `res.partner.bank` they are called `atrion_import_…`. The tables below leave them out.

## Mandates

A mandate is a managed property. Every mandate has its own Odoo company (`res.company`) for accounting.

### atrion.mandate

atrion: mandate. Module `atrion, atrion_api`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `company_id` | → `res.company` | yes | Company |
| `date_end` | date |  | End of management |
| `date_start` | date | yes | Start of management |
| `lang` | selection | yes | Language |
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
| `state_code` | char |  | Status code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(computed)* |
| `state_id` | → `atrion.master.mandate.state` | yes | Status |
| `team_id` | → `atrion.team` |  | Team: The team that looks after this mandate. |
| `termination_date` | date |  | Terminated on |
| `termination_reason_id` | → `atrion.master.termination.reason` |  | Termination reason |
| `unit_count` | integer |  | Number of units *(computed)* |
| `vacancy_count` | integer |  | Vacant units: Units vacant today for a reason that counts in the vacancy rate. *(computed)* |
| `vat_liable` | boolean |  | Liable for VAT: The bookkeeping of the mandate is registered for VAT, with the VAT number of the mandate company. |
| `vat_liable_start` | date |  | Liable for VAT from |
| `vat_option` | boolean |  | Opted for VAT: Default for new properties of the mandate: opted for VAT from the start of their management. The option itself is kept per property (#129). |


## Parties and memberships

A party is a person, a company or a community (such as a community of heirs). Its members are contacts with role, share and period.

### atrion.party

atrion: party. Module `atrion`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `community_default_role_id` | → `atrion.master.membership.role` |  | Default role of the members: Role a new member gets unless another is given. *(computed)* |
| `community_name_rule` | selection |  | Name rule: How atrion forms the name of a community of this kind from its current members. *(computed)* |
| `community_type_id` | → `atrion.master.community.type` |  | Kind of community |
| `decedent_id` | → `res.partner` |  | Deceased person: For a community of heirs: the person who left the estate. The community is named after this person. |
| `member_ids` | ⇄ `res.partner` |  | Current members *(computed)* |
| `membership_ids` | ⇇ `atrion.party.membership` |  | Memberships |
| `number` | char |  | Number: Given from the sequence atrion.party.number when the party is created. |
| `ownership_ids` | ⇇ `atrion.property.ownership` |  | Ownership |
| `partner_id` | → `res.partner` | yes | Address: Letters and invoices go to this contact. For a person or company it is the contact itself. |
| `party_letter_salutation` | char |  | Party letter salutation *(computed)* |
| `party_salutation` | char |  | Party salutation *(computed)* |
| `party_type_code` | char |  | Type code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(computed)* |
| `party_type_id` | → `atrion.master.party.type` | yes | Type |


### atrion.party.membership

atrion: party membership. Module `atrion`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `contact_id` | → `res.partner` | yes | Member |
| `correction_note` | text |  | Correction note |
| `date_end` | date |  | Member until: Last day it holds; empty while it is open. |
| `date_start` | date | yes | Member from |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | End reason |
| `is_current` | boolean |  | Current: Holds today. *(computed)* |
| `party_id` | → `atrion.party` | yes | Party |
| `role_id` | → `atrion.master.membership.role` | yes | Role |
| `role_label` | char |  | Role of the member: The role by the gender of the member: Eigentümerin, Eigentümer, else neutral. *(computed)* |
| `share` | float |  | Share: Fraction between 0 and 1, for example a co-ownership quota. |


## Contacts

Contacts are Odoo's `res.partner`. atrion adds fields with the prefix `atrion_` and keeps communication channels in a model of its own.

### res.partner

Odoo model. Only the fields atrion and its modules add or change are listed here.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_communication_ids` | ⇇ `atrion.communication` |  | Communication |
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `atrion_is_party_address` | boolean |  | Address of a community: The address contact of a community party; it is never a member itself. |
| `atrion_managed` | boolean |  | atrion contact: Set by atrion when it uses this contact. atrion screens, REST and MCP show only these. |
| `atrion_membership_ids` | ⇇ `atrion.party.membership` |  | Party memberships |
| `atrion_merged_ids` | ⇇ `atrion.merged.contact` |  | Merged contacts: Duplicates merged into this contact, with the import keys a later import run finds it by. |
| `atrion_name_key` | char |  | Name for duplicate search |
| `atrion_notification_channel_id` | → `atrion.master.notification.channel` |  | Notification channel: How letters and notices reach the contact. |
| `atrion_party_id` | → `atrion.party` |  | Party of this address *(computed)* |
| `atrion_search_key` | char |  | Search key: Short name to find the contact quickly. |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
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
| `type` | selection |  | Address Type |


### atrion.communication

atrion: communication. Module `atrion`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `communication_type_code` | char |  | Type code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(computed)* |
| `communication_type_id` | → `atrion.master.communication.type` | yes | Type |
| `is_default` | boolean |  | Default: Default of its type; phone and email go to the contact. |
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
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `atrion_holder_address` | char |  | Holder address: Address of a different account holder. |
| `atrion_note` | char |  | Note |
| `atrion_usage_id` | → `atrion.master.bank.usage` |  | Usage |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `l10n_ch_bank_id` | → `l10n_ch.bank` |  | Bank (master): The bank of the IID in the SIX bank master, set from the IBAN. |
| `l10n_ch_bank_notice` | selection |  | Bank notice |
| `l10n_ch_bank_notice_text` | char |  | Bank notice text *(computed)* |
| `l10n_ch_iid` | integer |  | IID: Positions 5 to 9 of a Swiss or Liechtenstein IBAN. |


## Organisation

The management company is the one `res.company` with `atrion_is_management_company`. Management units divide it. Teams (Permissions app) look after mandates.

### res.company

Odoo model. Only the fields atrion and its modules add or change are listed here.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `atrion_is_management_company` | boolean |  | Management company: The real estate management firm itself, as opposed to the companies of its mandates. |
| `atrion_mandate_id` | → `atrion.mandate` |  | Mandate: Set for the company of a mandate. |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |


### atrion.management.unit

atrion: management unit. Module `atrion`, inherits `atrion.master.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `code` | char | yes | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(computed)* |
| `management_company_id` | → `res.company` | yes | Management company |
| `name` | char | yes | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(computed)* |
| `partner_id` | → `res.partner` |  | Address: Address and sender of letters from this unit. |
| `sequence` | integer |  | Sequence |
| `team_ids` | ⇄ `atrion.team` |  | Teams: The teams that work for this management unit. |
| `user_ids` | ⇄ `res.users` |  | Users: atrion Users who see the mandates of this management unit. |


### atrion.team

atrion: team. Module `atrion`, inherits `atrion.import.mixin`, `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `clerk_user_id` | → `res.users` |  | Clerk |
| `code` | char |  | Code: Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `email` | char |  | E-mail |
| `management_unit_ids` | ⇄ `atrion.management.unit` |  | Management units: The management units the team works for. |
| `mandate_count` | integer |  | Number of mandates *(computed)* |
| `mandate_ids` | ⇇ `atrion.mandate` |  | Mandates |
| `member_ids` | ⇄ `res.users` |  | Members |
| `name` | char | yes | Name |
| `phone` | char |  | Phone |
| `responsible_user_id` | → `res.users` |  | Responsible |
| `sequence` | integer |  | Sequence |


### res.users

Odoo model. Only the fields atrion and its modules add or change are listed here.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `atrion_management_unit_ids` | ⇄ `atrion.management.unit` |  | Management units: An atrion User sees the mandates of these management units only. |
| `atrion_team_ids` | ⇄ `atrion.team` |  | Teams: The teams the user is a member of. |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |


## Import

An import run groups all writes of a migration from a previous system and can be undone.

### atrion.import.run

atrion: import run. Module `atrion`, inherits `atrion.public.id.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `atrion_uuid` | char |  | Public ID: UUID by which REST and MCP name this record; it never changes. |
| `created_count` | integer |  | Created: Records created, all kinds together (report: created). |
| `date_end` | datetime |  | Finished |
| `date_start` | datetime | yes | Started |
| `dry_run_names` | json |  | Contacts of the dry run: Name keys a dry run would have created, so that it refuses the same duplicates as the import. Emptied when the run finishes. |
| `kind` | selection | yes | Kind |
| `operator` | char |  | Run by: The person who ran the import in the importer; the user is its technical user. |
| `refused_count` | integer |  | Refused: Records atrion refused, all kinds together (report: refused). |
| `report` | json |  | Report: Counts per kind of data; no values of records. |
| `source` | selection | yes | Import source |
| `state` | selection | yes | Status |
| `user_id` | → `res.users` | yes | Started by |


## Master data

All selection lists have the same fields from `atrion.master.mixin`. Locked lists (`atrion.master.locked.mixin`) come with atrion and cannot be changed; programs refer to their values through `code`.

| Model | Description | Editable |
|---|---|---|
| `atrion.master.bank.usage` | bank account usage | no, locked |
| `atrion.master.communication.type` | communication type | no, locked |
| `atrion.master.community.type` | kind of community | no, locked |
| `atrion.master.floor` | floor | no, locked |
| `atrion.master.management.scope` | kind of management | no, locked |
| `atrion.master.mandate.state` | mandate status | no, locked |
| `atrion.master.mandate.type` | mandate type | no, locked |
| `atrion.master.membership.end.reason` | membership end reason | no, locked |
| `atrion.master.membership.role` | membership role | no, locked |
| `atrion.master.notification.channel` | notification channel | no, locked |
| `atrion.master.party.type` | party type | no, locked |
| `atrion.master.property.type` | property type | no, locked |
| `atrion.master.termination.reason` | termination reason | no, locked |
| `atrion.master.unit.type` | unit type | no, locked |
| `atrion.master.unit.usage` | unit usage | no, locked |
| `atrion.master.vacancy.reason` | vacancy reason | no, locked |

Common fields:

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active |
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `code` | char | yes | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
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

Municipality (Switzerland). Module `l10n_ch_locality`.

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
| `l10n_ch_bfs_number` | integer |  | BFS canton number: Number of the canton in the official commune register of the Federal Statistical Office, e.g. 1 for Zurich. |


### l10n_ch.locality.run

Update of the Swiss localities or municipalities. Module `l10n_ch_locality`.

| Field | Type | Required | Meaning |
|---|---|---|---|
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

Swiss bank master entry (IID). Module `l10n_ch_bank_master`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `account_count` | integer |  | Account Count *(computed)* |
| `account_ids` | ⇇ `res.partner.bank` |  | Bank accounts |
| `active` | boolean |  | Active |
| `bic` | char |  | BIC |
| `building_number` | char |  | Building Number |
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
| `in_liquidation` | boolean |  | In Liquidation |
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
| `valid_from` | date |  | Valid From |
| `valid_to` | date |  | Valid To |
| `zip` | char |  | Postcode |


### l10n_ch.bank.run

Update of the Swiss bank master. Module `l10n_ch_bank_master`.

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
| `register` | selection | yes | Register |
| `source_url` | char |  | Source |
| `started_at` | datetime | yes | Started |
| `state` | selection | yes | State |
| `trigger` | selection | yes | Trigger |
| `unchanged_file` | boolean |  | Same file as last time |
| `user_id` | → `res.users` |  | Started by |


## Interface

The models of the atrion API app for clients, keys, OAuth and limits. For usage see [API](../api/index.md) and [MCP](../mcp/index.md).

### atrion.api.client

atrion: API client. Module `atrion_api`, inherits `atrion.history.mixin`, `mail.activity.mixin`, `mail.thread`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `access` | selection | yes | Access: Read only: only operations that change nothing, with read-only keys. |
| `active` | boolean |  | Active |
| `all_mandates` | boolean |  | All mandates: All mandates, also the ones created later (onboarding and operation). |
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `code` | char | yes | Short name: 3 to 32 characters: lowercase letters, digits and hyphens, e.g. abacus-export. |
| `expires_at` | date | yes | Client valid until: At most one year ahead. Afterwards the client is deactivated and its keys deleted. |
| `expires_soon` | boolean |  | Expires Soon *(computed)* |
| `expiry_reminded` | boolean |  | Expiry reminded |
| `key_count` | integer |  | Active keys *(computed)* |
| `key_ids` | ⇇ `atrion.api.client.key` |  | Keys |
| `mandate_count` | integer |  | Number of mandates *(computed)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandates: The mandates the client may see. Empty: none. |
| `oauth_client_id` | char |  | OAuth client ID *(computed)* |
| `oauth_client_ids` | ⇇ `atrion.oauth.client` |  | OAuth access |
| `oauth_scopes` | selection | yes | OAuth scopes: What tokens from client_credentials are valid for. |
| `purpose` | text | yes | Purpose |
| `responsible_id` | → `res.users` | yes | API responsible |
| `user_id` | → `res.users` | yes | Technical user |


### atrion.api.client.key

atrion: key of an API client. Module `atrion_api`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `client_id` | → `atrion.api.client` |  | API client |
| `expiration_date` | datetime |  | Valid until |
| `name` | char |  | Name |
| `scope` | char |  | Scope |


### atrion.oauth.client

atrion: OAuth client. Module `atrion_api`, inherits `atrion.history.mixin`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `active` | boolean |  | Active: Inactive: no new tokens. |
| `api_client_id` | → `atrion.api.client` |  | API client |
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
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
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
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
| `atrion_history_html` | html |  | History: The changes of this record as the audit recorded them; they appear about a minute later. *(computed)* |
| `client_id` | → `atrion.oauth.client` | yes | App |
| `expires_at` | datetime | yes | Valid until |
| `last_used_at` | datetime |  | Last renewal |
| `previous_hashes` | json |  | Previous Hashes |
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
