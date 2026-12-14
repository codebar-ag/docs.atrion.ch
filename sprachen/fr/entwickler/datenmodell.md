---
description: "Le modèle de données d'atrion : mandats, parties, contacts, données de base et interface avec tous les champs, généré à partir du code."
---

<!-- Erzeugt von scripts/gen_datenmodell.py aus docs/entwickler/datenmodell.json, bitte nicht von Hand ändern. -->

# Modèle de données

Les modèles qu'atrion ajoute à Odoo, avec tous leurs champs propres. Les champs d'Odoo lui-même ne figurent pas ici. La façon dont atrion s'appuie sur Odoo est décrite sous [atrion et Odoo](aufbau.md).

## Vue d'ensemble

Les références les plus importantes (`many2one`). Mandat est `atrion.mandate`, partie `atrion.party`, affiliation `atrion.party.membership`, contact `res.partner`, entreprise `res.company`, gérance `atrion.management.unit`. Un mandat a pour titulaire soit un contact, soit une partie.

```mermaid
erDiagram
    Mandat }o--|| Entreprise : "propre entreprise"
    Mandat }o--|| Gerance : "gérance"
    Mandat }o--o| Contact : "titulaire"
    Mandat }o--o| Partie : "titulaire"
    Partie }o--|| Contact : "adresse"
    Affiliation }o--|| Partie : "partie"
    Affiliation }o--|| Contact : "membre"
    Communication }o--|| Contact : "contact"
    Gerance }o--|| Entreprise : "société de gérance"
    Mandat }o--o| Equipe : "équipe"
```

**Clés d'import.** Chaque modèle métier hérite de `atrion.import.mixin` avec `import_source`, `import_internal_key`, `import_reference`, `import_date` et `import_run_id`. Pour `res.partner` et `res.partner.bank`, ils s'appellent `atrion_import_…`. Les tableaux ci-dessous les omettent.

## Mandats

Un mandat est un immeuble géré. Chaque mandat a sa propre entreprise Odoo (`res.company`) pour la comptabilité.

### atrion.mandate

atrion: mandate. Module `atrion, atrion_api, atrion_permissions`, hérite de `atrion.api.mixin`, `atrion.import.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Active |
| `company_id` | → `res.company` | oui | Company |
| `date_end` | date |  | End of management |
| `date_start` | date | oui | Start of management |
| `lang` | selection | oui | Language |
| `legal_owner_contact_id` | → `res.partner` |  | Legal owner (contact) |
| `legal_owner_membership_ids` | ⇇ `atrion.party.membership` |  | Members of the party *(calculé)* |
| `legal_owner_partner_id` | → `res.partner` |  | Owner address: The contact itself, or the address contact of the party; it is the address of the company. |
| `legal_owner_party_id` | → `atrion.party` |  | Legal owner (party) |
| `legal_owner_type` | selection | oui | Legal owner is a |
| `management_company_id` | → `res.company` | oui | Managed by |
| `management_scope_id` | → `atrion.master.management.scope` | oui | Kind of management |
| `management_unit_id` | → `atrion.management.unit` | oui | Management unit |
| `mandate_type_id` | → `atrion.master.mandate.type` | oui | Mandate type |
| `number` | char | oui | Number |
| `opened_at` | datetime |  | Opened at |
| `opened_by_id` | → `res.users` |  | Opened by |
| `opened_channel` | selection |  | Opened through |
| `retention_years` | integer | oui | Retention (years): At least 10 years (Swiss Code of Obligations, art. 958f). |
| `state_code` | char |  | Status code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(calculé)* |
| `state_id` | → `atrion.master.mandate.state` | oui | Status |
| `team_id` | → `atrion.team` |  | Team: The team that looks after this mandate. |
| `termination_date` | date |  | Terminated on |
| `termination_reason_id` | → `atrion.master.termination.reason` |  | Termination reason |
| `vat_option` | boolean |  | Opted for VAT |


## Parties et affiliations

Une partie est une personne, une entreprise ou une communauté (par exemple une communauté héréditaire). Ses membres sont des contacts avec rôle, part et période.

### atrion.party

atrion: party. Module `atrion`, hérite de `atrion.api.mixin`, `atrion.import.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Active |
| `community_type_id` | → `atrion.master.community.type` |  | Kind of community |
| `member_ids` | ⇄ `res.partner` |  | Current members *(calculé)* |
| `membership_ids` | ⇇ `atrion.party.membership` |  | Memberships |
| `number` | char |  | Number: Given from the sequence atrion.party.number when the party is created. |
| `partner_id` | → `res.partner` | oui | Address: Letters and invoices go to this contact. For a person or company it is the contact itself. |
| `party_letter_salutation` | char |  | Party letter salutation *(calculé)* |
| `party_salutation` | char |  | Party salutation *(calculé)* |
| `party_type_code` | char |  | Type code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(calculé)* |
| `party_type_id` | → `atrion.master.party.type` | oui | Type |


### atrion.party.membership

atrion: party membership. Module `atrion`, hérite de `atrion.api.mixin`, `atrion.import.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Active |
| `contact_id` | → `res.partner` | oui | Member |
| `correction_note` | text |  | Correction note |
| `date_end` | date |  | Member until |
| `date_start` | date | oui | Member from |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | End reason |
| `is_current` | boolean |  | Current *(calculé)* |
| `party_id` | → `atrion.party` | oui | Party |
| `role_id` | → `atrion.master.membership.role` | oui | Role |
| `share` | float |  | Share: Fraction between 0 and 1, for example a co-ownership quota. |


## Contacts

Les contacts sont les `res.partner` d'Odoo. atrion ajoute des champs avec le préfixe `atrion_` et gère les moyens de communication dans un modèle propre.

### res.partner

Modèle d'Odoo. Seuls les champs qu'atrion ajoute ou modifie figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_academic_title` | char |  | Academic title: For example Dr. or Prof. |
| `atrion_address_block` | text |  | Address block: Recipient block by Swiss postal standard. |
| `atrion_address_block_manual` | boolean |  | Address block by hand: Keep the address block as typed; it is no longer generated. |
| `atrion_address_type_id` | → `atrion.master.address.type` |  | Address type: Kept in Odoo's own field type, which Odoo uses for invoice and delivery addresses. *(calculé)* |
| `atrion_business_uid` | char |  | UID: Swiss business identification number, CHE-123.456.789. |
| `atrion_canton_of_origin_id` | → `res.country.state` |  | Canton of origin |
| `atrion_care_of` | char |  | c/o |
| `atrion_commercial_register` | char |  | Commercial register number |
| `atrion_communication_ids` | ⇇ `atrion.communication` |  | Communication |
| `atrion_date_end` | date |  | Valid until |
| `atrion_date_of_birth` | date |  | Date of birth |
| `atrion_date_of_death` | date |  | Date of death |
| `atrion_date_start` | date |  | Valid from |
| `atrion_employer` | char |  | Employer |
| `atrion_first_name` | char |  | First name |
| `atrion_gender_id` | → `atrion.master.gender` |  | Gender |
| `atrion_house_number_suffix` | char |  | House number suffix: For example a in 12a. |
| `atrion_industry_id` | → `atrion.master.industry` |  | Industry or occupation: Industry of a company or occupation of a person; maintained in Stammdaten. |
| `atrion_is_party_address` | boolean |  | Address of a community: The address contact of a community party; it is never a member itself. |
| `atrion_last_name` | char |  | Last name |
| `atrion_legal_form_id` | → `atrion.master.legal.form` |  | Legal form |
| `atrion_letter_salutation` | char |  | Letter salutation *(calculé)* |
| `atrion_managed` | boolean |  | atrion contact: Set by atrion when it uses this contact. atrion screens, REST and MCP show only these. |
| `atrion_marital_status_id` | → `atrion.master.marital.status` |  | Marital status |
| `atrion_membership_ids` | ⇇ `atrion.party.membership` |  | Party memberships |
| `atrion_name_addition` | char |  | Name addition: Extra line in the address block. |
| `atrion_name_key` | char |  | Name for duplicate search |
| `atrion_nationality_id` | → `res.country` |  | Nationality |
| `atrion_nickname` | char |  | Nickname |
| `atrion_notification_channel_id` | → `atrion.master.notification.channel` |  | Notification channel: How letters and notices reach the contact. |
| `atrion_party_id` | → `atrion.party` |  | Party of this address *(calculé)* |
| `atrion_place_of_origin` | char |  | Place of origin |
| `atrion_po_box` | char |  | PO box |
| `atrion_reported_date` | date |  | Reported on: When the change of address was reported. |
| `atrion_residence_permit_id` | → `atrion.master.residence.permit` |  | Residence permit |
| `atrion_residence_permit_until` | date |  | Residence permit until |
| `atrion_salutation` | char |  | Salutation *(calculé)* |
| `atrion_search_key` | char |  | Search key: Short name to find the contact quickly. |
| `company_type` | selection |  | Company Type: Switch between a person and a company; the same as "Is a Company". *(calculé)* |
| `is_company` | boolean |  | Is a Company: Check if the contact is a company, otherwise it is a person |
| `type` | selection |  | Address Type |


### atrion.communication

atrion: communication. Module `atrion`, hérite de `atrion.import.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Active |
| `communication_type_code` | char |  | Type code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(calculé)* |
| `communication_type_id` | → `atrion.master.communication.type` | oui | Type |
| `is_default` | boolean |  | Default: Default of its type; phone and email go to the contact. |
| `note` | char |  | Note: For example: only in the evening. |
| `partner_id` | → `res.partner` | oui | Contact |
| `sequence` | integer |  | Sequence |
| `value` | char | oui | Value |


### res.partner.bank

Modèle d'Odoo. Seuls les champs qu'atrion ajoute ou modifie figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_date_end` | date |  | Valid until |
| `atrion_date_start` | date |  | Valid from |
| `atrion_holder_address` | char |  | Holder address: Address of a different account holder. |
| `atrion_note` | char |  | Note |
| `atrion_usage_id` | → `atrion.master.bank.usage` |  | Usage |


## Organisation

La société de gérance est l'unique `res.company` avec `atrion_is_management_company`. Les gérances la divisent en unités. Les équipes (app Autorisations) s'occupent des mandats.

### res.company

Modèle d'Odoo. Seuls les champs qu'atrion ajoute ou modifie figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_is_management_company` | boolean |  | Management company: The real estate management firm itself, as opposed to the companies of its mandates. |
| `atrion_mandate_id` | → `atrion.mandate` |  | Mandate: Set for the company of a mandate. |


### atrion.management.unit

atrion: management unit. Module `atrion, atrion_permissions`, hérite de `atrion.master.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Active |
| `code` | char | oui | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(calculé)* |
| `management_company_id` | → `res.company` | oui | Management company |
| `name` | char | oui | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(calculé)* |
| `partner_id` | → `res.partner` |  | Address: Address and sender of letters from this unit. |
| `sequence` | integer |  | Sequence |
| `team_ids` | ⇄ `atrion.team` |  | Teams: The teams that work for this management unit. |
| `user_ids` | ⇄ `res.users` |  | Users: atrion Users who see the mandates of this management unit. |


### atrion.team

atrion: team. Module `atrion_permissions`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Active |
| `clerk_user_id` | → `res.users` |  | Clerk |
| `code` | char |  | Code: Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `email` | char |  | E-mail |
| `management_unit_ids` | ⇄ `atrion.management.unit` |  | Management units: The management units the team works for. |
| `mandate_count` | integer |  | Number of mandates *(calculé)* |
| `mandate_ids` | ⇇ `atrion.mandate` |  | Mandates |
| `member_ids` | ⇄ `res.users` |  | Members |
| `name` | char | oui | Name |
| `phone` | char |  | Phone |
| `responsible_user_id` | → `res.users` |  | Responsible |
| `sequence` | integer |  | Sequence |


### res.users

Modèle d'Odoo. Seuls les champs qu'atrion ajoute ou modifie figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_management_unit_ids` | ⇄ `atrion.management.unit` |  | Management units: An atrion User sees the mandates of these management units only. |
| `atrion_team_ids` | ⇄ `atrion.team` |  | Teams: The teams the user is a member of. |


## Import

Un import regroupe toutes les écritures d'une reprise depuis un ancien système et peut être annulé.

### atrion.import.run

atrion: import run. Module `atrion`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `date_end` | datetime |  | Finished |
| `date_start` | datetime | oui | Started |
| `kind` | selection | oui | Kind |
| `report` | json |  | Report: Counts per kind of data; no values of records. |
| `source` | selection | oui | Import source |
| `state` | selection | oui | Status |
| `user_id` | → `res.users` | oui | Started by |


## Données de base

Toutes les listes de sélection ont les mêmes champs issus de `atrion.master.mixin`. Les listes verrouillées (`atrion.master.locked.mixin`) sont livrées avec atrion et ne peuvent pas être modifiées ; les programmes renvoient à leurs valeurs par `code`.

| Modèle | Description | Modifiable |
|---|---|---|
| `atrion.master.address.type` | address type | non, verrouillée |
| `atrion.master.bank.usage` | bank account usage | non, verrouillée |
| `atrion.master.communication.type` | communication type | non, verrouillée |
| `atrion.master.community.type` | kind of community | non, verrouillée |
| `atrion.master.gender` | gender | non, verrouillée |
| `atrion.master.industry` | industry or occupation | oui |
| `atrion.master.legal.form` | legal form | non, verrouillée |
| `atrion.master.management.scope` | kind of management | non, verrouillée |
| `atrion.master.mandate.state` | mandate status | non, verrouillée |
| `atrion.master.mandate.type` | mandate type | non, verrouillée |
| `atrion.master.marital.status` | marital status | non, verrouillée |
| `atrion.master.membership.end.reason` | membership end reason | non, verrouillée |
| `atrion.master.membership.role` | membership role | non, verrouillée |
| `atrion.master.notification.channel` | notification channel | non, verrouillée |
| `atrion.master.party.type` | party type | non, verrouillée |
| `atrion.master.residence.permit` | residence permit | non, verrouillée |
| `atrion.master.termination.reason` | termination reason | non, verrouillée |

Champs communs :

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Active |
| `code` | char | oui | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(calculé)* |
| `name` | char | oui | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(calculé)* |
| `sequence` | integer |  | Sequence |

## Interface

Les modèles de l'app atrion API pour les clients, les clés, OAuth et les limites. Pour l'utilisation, voir [API](../api/index.md) et [MCP](../mcp/index.md).

### atrion.api.client

atrion: API client. Module `atrion_api`, hérite de `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `access` | selection | oui | Access: Read only: only operations that change nothing, with read-only keys. |
| `active` | boolean |  | Active |
| `all_mandates` | boolean |  | All mandates: All mandates, also the ones created later (onboarding and operation). |
| `code` | char | oui | Short name: 3 to 32 characters: lowercase letters, digits and hyphens, e.g. abacus-export. |
| `expires_at` | date | oui | Valid until: At most one year ahead. Afterwards the client is deactivated and its keys deleted. |
| `expires_soon` | boolean |  | Expires Soon *(calculé)* |
| `expiry_reminded` | boolean |  | Expiry reminded |
| `key_count` | integer |  | Active keys *(calculé)* |
| `key_ids` | ⇇ `atrion.api.client.key` |  | Keys |
| `mandate_count` | integer |  | Number of mandates *(calculé)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandates: The mandates the client may see. Empty: none. |
| `oauth_client_id` | char |  | OAuth client ID *(calculé)* |
| `oauth_client_ids` | ⇇ `atrion.oauth.client` |  | OAuth access |
| `oauth_scopes` | selection | oui | OAuth scopes: What tokens from client_credentials are valid for. |
| `purpose` | text | oui | Purpose |
| `responsible_id` | → `res.users` | oui | Responsible |
| `user_id` | → `res.users` | oui | Technical user |


### atrion.api.client.key

atrion: key of an API client. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `client_id` | → `atrion.api.client` |  | API client |
| `expiration_date` | datetime |  | Valid until |
| `name` | char |  | Name |
| `scope` | char |  | Scope |


### atrion.oauth.client

atrion: OAuth client. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Active: Inactive: no new tokens. |
| `api_client_id` | → `atrion.api.client` |  | API client |
| `client_id` | char | oui | Client ID |
| `client_uri` | char |  | Website |
| `confidential` | boolean |  | With secret: The client authenticates with a secret (client_secret_post or client_secret_basic); without, it is a public client with PKCE. |
| `grant_count` | integer |  | Connections *(calculé)* |
| `grant_ids` | ⇇ `atrion.oauth.grant` |  | Consents |
| `has_secret` | boolean |  | Secret set *(calculé)* |
| `last_used_at` | datetime |  | Last token |
| `metadata_fetched_at` | datetime |  | Metadata loaded on |
| `name` | char | oui | Name |
| `redirect_uris` | text |  | Redirect URIs: Exact addresses, one per line. |
| `registration_type` | selection | oui | Origin |
| `scopes` | selection | oui | Scopes |
| `secret_hash` | char |  | Secret (hash) |
| `template_id` | → `atrion.oauth.client.template` |  | Template: Fills in the known redirect URIs of the client. |


### atrion.oauth.client.template

atrion: OAuth client template. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `confidential` | boolean |  | With secret |
| `name` | char | oui | Name |
| `note` | text |  | Note |
| `redirect_uris` | text | oui | Redirect URIs: One address per line. |
| `scopes` | selection | oui | Scopes |
| `sequence` | integer |  | Sequence |


### atrion.oauth.grant

atrion: connected app. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `apikey_id` | integer |  | Access token |
| `client_id` | → `atrion.oauth.client` | oui | App |
| `expires_at` | datetime | oui | Valid until |
| `last_used_at` | datetime |  | Last renewal |
| `previous_hashes` | json |  | Previous Hashes |
| `refresh_token_hash` | char |  | Refresh Token Hash |
| `revoked_at` | datetime |  | Revoked on |
| `scopes` | char | oui | Scopes |
| `state` | selection |  | Status *(calculé)* |
| `user_id` | → `res.users` | oui | Person |


### atrion.oauth.code

atrion: OAuth authorization code. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `client_id` | → `atrion.oauth.client` | oui | Client |
| `code_challenge` | char | oui | Code Challenge |
| `code_hash` | char | oui | Code Hash |
| `duration_days` | integer | oui | Duration Days |
| `expires_at` | datetime | oui | Expires At |
| `grant_id` | → `atrion.oauth.grant` |  | Grant |
| `redeemed_at` | datetime |  | Redeemed At |
| `redirect_uri` | char | oui | Redirect Uri |
| `scopes` | char | oui | Scopes |
| `user_id` | → `res.users` | oui | User |


### atrion.rate.limit

atrion: rate limit. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Active |
| `channel` | selection | oui | Interface |
| `limit` | integer | oui | Requests allowed |
| `name` | char | oui | Name |
| `operation_kind` | selection | oui | Requests |
| `subject` | selection | oui | Counted per |
| `user_id` | → `res.users` |  | Only for: Only for this person or the user of this API client. Such a rule replaces the general rules for persons and clients. |
| `window_seconds` | integer | oui | Window (seconds) |


### atrion.idempotency

atrion: idempotency key. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `headers` | json |  | Headers |
| `input_hash` | char | oui | Input hash |
| `key` | char | oui | Key |
| `operation` | char | oui | Operation |
| `response` | json |  | Response |
| `status_code` | integer | oui | Status |
| `user_id` | → `res.users` | oui | User |
