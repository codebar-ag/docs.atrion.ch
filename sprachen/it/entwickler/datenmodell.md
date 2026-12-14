---
description: "Il modello di dati di atrion: mandati, parti, contatti, dati di base e interfaccia con tutti i campi, generato dal codice."
---

<!-- Erzeugt von scripts/gen_datenmodell.py aus docs/entwickler/datenmodell.json, bitte nicht von Hand ändern. -->

# Modello di dati

I modelli che atrion aggiunge a Odoo, con tutti i loro campi. I campi di Odoo stesso non figurano qui. Come atrion si basa su Odoo è descritto in [atrion e Odoo](aufbau.md).

## Panoramica

I riferimenti più importanti (`many2one`). Mandato è `atrion.mandate`, parte `atrion.party`, appartenenza `atrion.party.membership`, contatto `res.partner`, azienda `res.company`, amministrazione `atrion.management.unit`. Un mandato ha come titolare un contatto o una parte.

```mermaid
erDiagram
    Mandato }o--|| Azienda : "azienda propria"
    Mandato }o--|| Amministrazione : "amministrazione"
    Mandato }o--o| Contatto : "titolare"
    Mandato }o--o| Parte : "titolare"
    Parte }o--|| Contatto : "indirizzo"
    Appartenenza }o--|| Parte : "parte"
    Appartenenza }o--|| Contatto : "membro"
    Comunicazione }o--|| Contatto : "contatto"
    Amministrazione }o--|| Azienda : "società di amministrazione"
    Mandato }o--o| Team : "team"
```

**Chiavi di importazione.** Ogni modello di business eredita `atrion.import.mixin` con `import_source`, `import_internal_key`, `import_reference`, `import_date` e `import_run_id`. Per `res.partner` e `res.partner.bank` si chiamano `atrion_import_…`. Le tabelle qui sotto li omettono.

## Mandati

Un mandato è un immobile amministrato. Ogni mandato ha la propria azienda Odoo (`res.company`) per la contabilità.

### atrion.mandate

atrion: mandate. Modulo `atrion, atrion_api, atrion_permissions`, eredita `atrion.api.mixin`, `atrion.import.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `company_id` | → `res.company` | sì | Company |
| `date_end` | date |  | End of management |
| `date_start` | date | sì | Start of management |
| `lang` | selection | sì | Language |
| `legal_owner_contact_id` | → `res.partner` |  | Legal owner (contact) |
| `legal_owner_membership_ids` | ⇇ `atrion.party.membership` |  | Members of the party *(calcolato)* |
| `legal_owner_partner_id` | → `res.partner` |  | Owner address: The contact itself, or the address contact of the party; it is the address of the company. |
| `legal_owner_party_id` | → `atrion.party` |  | Legal owner (party) |
| `legal_owner_type` | selection | sì | Legal owner is a |
| `management_company_id` | → `res.company` | sì | Managed by |
| `management_scope_id` | → `atrion.master.management.scope` | sì | Kind of management |
| `management_unit_id` | → `atrion.management.unit` | sì | Management unit |
| `mandate_type_id` | → `atrion.master.mandate.type` | sì | Mandate type |
| `number` | char | sì | Number |
| `opened_at` | datetime |  | Opened at |
| `opened_by_id` | → `res.users` |  | Opened by |
| `opened_channel` | selection |  | Opened through |
| `retention_years` | integer | sì | Retention (years): At least 10 years (Swiss Code of Obligations, art. 958f). |
| `state_code` | char |  | Status code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(calcolato)* |
| `state_id` | → `atrion.master.mandate.state` | sì | Status |
| `team_id` | → `atrion.team` |  | Team: The team that looks after this mandate. |
| `termination_date` | date |  | Terminated on |
| `termination_reason_id` | → `atrion.master.termination.reason` |  | Termination reason |
| `vat_option` | boolean |  | Opted for VAT |


## Parti e appartenenze

Una parte è una persona, un'azienda o una comunione (ad esempio una comunione ereditaria). I suoi membri sono contatti con ruolo, quota e periodo.

### atrion.party

atrion: party. Modulo `atrion`, eredita `atrion.api.mixin`, `atrion.import.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `community_type_id` | → `atrion.master.community.type` |  | Kind of community |
| `member_ids` | ⇄ `res.partner` |  | Current members *(calcolato)* |
| `membership_ids` | ⇇ `atrion.party.membership` |  | Memberships |
| `number` | char |  | Number: Given from the sequence atrion.party.number when the party is created. |
| `partner_id` | → `res.partner` | sì | Address: Letters and invoices go to this contact. For a person or company it is the contact itself. |
| `party_letter_salutation` | char |  | Party letter salutation *(calcolato)* |
| `party_salutation` | char |  | Party salutation *(calcolato)* |
| `party_type_code` | char |  | Type code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(calcolato)* |
| `party_type_id` | → `atrion.master.party.type` | sì | Type |


### atrion.party.membership

atrion: party membership. Modulo `atrion`, eredita `atrion.api.mixin`, `atrion.import.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `contact_id` | → `res.partner` | sì | Member |
| `correction_note` | text |  | Correction note |
| `date_end` | date |  | Member until |
| `date_start` | date | sì | Member from |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | End reason |
| `is_current` | boolean |  | Current *(calcolato)* |
| `party_id` | → `atrion.party` | sì | Party |
| `role_id` | → `atrion.master.membership.role` | sì | Role |
| `share` | float |  | Share: Fraction between 0 and 1, for example a co-ownership quota. |


## Contatti

I contatti sono i `res.partner` di Odoo. atrion aggiunge campi con il prefisso `atrion_` e gestisce i canali di comunicazione in un modello proprio.

### res.partner

Modello di Odoo. Qui figurano solo i campi che atrion aggiunge o modifica.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_academic_title` | char |  | Academic title: For example Dr. or Prof. |
| `atrion_address_block` | text |  | Address block: Recipient block by Swiss postal standard. |
| `atrion_address_block_manual` | boolean |  | Address block by hand: Keep the address block as typed; it is no longer generated. |
| `atrion_address_type_id` | → `atrion.master.address.type` |  | Address type: Kept in Odoo's own field type, which Odoo uses for invoice and delivery addresses. *(calcolato)* |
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
| `atrion_letter_salutation` | char |  | Letter salutation *(calcolato)* |
| `atrion_managed` | boolean |  | atrion contact: Set by atrion when it uses this contact. atrion screens, REST and MCP show only these. |
| `atrion_marital_status_id` | → `atrion.master.marital.status` |  | Marital status |
| `atrion_membership_ids` | ⇇ `atrion.party.membership` |  | Party memberships |
| `atrion_name_addition` | char |  | Name addition: Extra line in the address block. |
| `atrion_name_key` | char |  | Name for duplicate search |
| `atrion_nationality_id` | → `res.country` |  | Nationality |
| `atrion_nickname` | char |  | Nickname |
| `atrion_notification_channel_id` | → `atrion.master.notification.channel` |  | Notification channel: How letters and notices reach the contact. |
| `atrion_party_id` | → `atrion.party` |  | Party of this address *(calcolato)* |
| `atrion_place_of_origin` | char |  | Place of origin |
| `atrion_po_box` | char |  | PO box |
| `atrion_reported_date` | date |  | Reported on: When the change of address was reported. |
| `atrion_residence_permit_id` | → `atrion.master.residence.permit` |  | Residence permit |
| `atrion_residence_permit_until` | date |  | Residence permit until |
| `atrion_salutation` | char |  | Salutation *(calcolato)* |
| `atrion_search_key` | char |  | Search key: Short name to find the contact quickly. |
| `company_type` | selection |  | Company Type: Switch between a person and a company; the same as "Is a Company". *(calcolato)* |
| `is_company` | boolean |  | Is a Company: Check if the contact is a company, otherwise it is a person |
| `type` | selection |  | Address Type |


### atrion.communication

atrion: communication. Modulo `atrion`, eredita `atrion.import.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `communication_type_code` | char |  | Type code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(calcolato)* |
| `communication_type_id` | → `atrion.master.communication.type` | sì | Type |
| `is_default` | boolean |  | Default: Default of its type; phone and email go to the contact. |
| `note` | char |  | Note: For example: only in the evening. |
| `partner_id` | → `res.partner` | sì | Contact |
| `sequence` | integer |  | Sequence |
| `value` | char | sì | Value |


### res.partner.bank

Modello di Odoo. Qui figurano solo i campi che atrion aggiunge o modifica.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_date_end` | date |  | Valid until |
| `atrion_date_start` | date |  | Valid from |
| `atrion_holder_address` | char |  | Holder address: Address of a different account holder. |
| `atrion_note` | char |  | Note |
| `atrion_usage_id` | → `atrion.master.bank.usage` |  | Usage |


## Organizzazione

La società di amministrazione è l'unica `res.company` con `atrion_is_management_company`. Le amministrazioni la suddividono in unità. I team (app Autorizzazioni) seguono i mandati.

### res.company

Modello di Odoo. Qui figurano solo i campi che atrion aggiunge o modifica.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_is_management_company` | boolean |  | Management company: The real estate management firm itself, as opposed to the companies of its mandates. |
| `atrion_mandate_id` | → `atrion.mandate` |  | Mandate: Set for the company of a mandate. |


### atrion.management.unit

atrion: management unit. Modulo `atrion, atrion_permissions`, eredita `atrion.master.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `code` | char | sì | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(calcolato)* |
| `management_company_id` | → `res.company` | sì | Management company |
| `name` | char | sì | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(calcolato)* |
| `partner_id` | → `res.partner` |  | Address: Address and sender of letters from this unit. |
| `sequence` | integer |  | Sequence |
| `team_ids` | ⇄ `atrion.team` |  | Teams: The teams that work for this management unit. |
| `user_ids` | ⇄ `res.users` |  | Users: atrion Users who see the mandates of this management unit. |


### atrion.team

atrion: team. Modulo `atrion_permissions`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `clerk_user_id` | → `res.users` |  | Clerk |
| `code` | char |  | Code: Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `email` | char |  | E-mail |
| `management_unit_ids` | ⇄ `atrion.management.unit` |  | Management units: The management units the team works for. |
| `mandate_count` | integer |  | Number of mandates *(calcolato)* |
| `mandate_ids` | ⇇ `atrion.mandate` |  | Mandates |
| `member_ids` | ⇄ `res.users` |  | Members |
| `name` | char | sì | Name |
| `phone` | char |  | Phone |
| `responsible_user_id` | → `res.users` |  | Responsible |
| `sequence` | integer |  | Sequence |


### res.users

Modello di Odoo. Qui figurano solo i campi che atrion aggiunge o modifica.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_management_unit_ids` | ⇄ `atrion.management.unit` |  | Management units: An atrion User sees the mandates of these management units only. |
| `atrion_team_ids` | ⇄ `atrion.team` |  | Teams: The teams the user is a member of. |


## Importazione

Un'importazione raggruppa tutte le scritture di una migrazione da un sistema precedente e si può annullare.

### atrion.import.run

atrion: import run. Modulo `atrion`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `date_end` | datetime |  | Finished |
| `date_start` | datetime | sì | Started |
| `kind` | selection | sì | Kind |
| `report` | json |  | Report: Counts per kind of data; no values of records. |
| `source` | selection | sì | Import source |
| `state` | selection | sì | Status |
| `user_id` | → `res.users` | sì | Started by |


## Dati di base

Tutti gli elenchi di selezione hanno gli stessi campi di `atrion.master.mixin`. Gli elenchi bloccati (`atrion.master.locked.mixin`) sono forniti con atrion e non si possono modificare; i programmi si riferiscono ai loro valori tramite `code`.

| Modello | Descrizione | Modificabile |
|---|---|---|
| `atrion.master.address.type` | address type | no, bloccato |
| `atrion.master.bank.usage` | bank account usage | no, bloccato |
| `atrion.master.communication.type` | communication type | no, bloccato |
| `atrion.master.community.type` | kind of community | no, bloccato |
| `atrion.master.gender` | gender | no, bloccato |
| `atrion.master.industry` | industry or occupation | sì |
| `atrion.master.legal.form` | legal form | no, bloccato |
| `atrion.master.management.scope` | kind of management | no, bloccato |
| `atrion.master.mandate.state` | mandate status | no, bloccato |
| `atrion.master.mandate.type` | mandate type | no, bloccato |
| `atrion.master.marital.status` | marital status | no, bloccato |
| `atrion.master.membership.end.reason` | membership end reason | no, bloccato |
| `atrion.master.membership.role` | membership role | no, bloccato |
| `atrion.master.notification.channel` | notification channel | no, bloccato |
| `atrion.master.party.type` | party type | no, bloccato |
| `atrion.master.residence.permit` | residence permit | no, bloccato |
| `atrion.master.termination.reason` | termination reason | no, bloccato |

Campi comuni:

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `code` | char | sì | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(calcolato)* |
| `name` | char | sì | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(calcolato)* |
| `sequence` | integer |  | Sequence |

## Interfaccia

I modelli dell'app atrion API per client, chiavi, OAuth e limiti. Per l'uso vedi [API](../api/index.md) e [MCP](../mcp/index.md).

### atrion.api.client

atrion: API client. Modulo `atrion_api`, eredita `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `access` | selection | sì | Access: Read only: only operations that change nothing, with read-only keys. |
| `active` | boolean |  | Active |
| `all_mandates` | boolean |  | All mandates: All mandates, also the ones created later (onboarding and operation). |
| `code` | char | sì | Short name: 3 to 32 characters: lowercase letters, digits and hyphens, e.g. abacus-export. |
| `expires_at` | date | sì | Valid until: At most one year ahead. Afterwards the client is deactivated and its keys deleted. |
| `expires_soon` | boolean |  | Expires Soon *(calcolato)* |
| `expiry_reminded` | boolean |  | Expiry reminded |
| `key_count` | integer |  | Active keys *(calcolato)* |
| `key_ids` | ⇇ `atrion.api.client.key` |  | Keys |
| `mandate_count` | integer |  | Number of mandates *(calcolato)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandates: The mandates the client may see. Empty: none. |
| `oauth_client_id` | char |  | OAuth client ID *(calcolato)* |
| `oauth_client_ids` | ⇇ `atrion.oauth.client` |  | OAuth access |
| `oauth_scopes` | selection | sì | OAuth scopes: What tokens from client_credentials are valid for. |
| `purpose` | text | sì | Purpose |
| `responsible_id` | → `res.users` | sì | Responsible |
| `user_id` | → `res.users` | sì | Technical user |


### atrion.api.client.key

atrion: key of an API client. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `client_id` | → `atrion.api.client` |  | API client |
| `expiration_date` | datetime |  | Valid until |
| `name` | char |  | Name |
| `scope` | char |  | Scope |


### atrion.oauth.client

atrion: OAuth client. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active: Inactive: no new tokens. |
| `api_client_id` | → `atrion.api.client` |  | API client |
| `client_id` | char | sì | Client ID |
| `client_uri` | char |  | Website |
| `confidential` | boolean |  | With secret: The client authenticates with a secret (client_secret_post or client_secret_basic); without, it is a public client with PKCE. |
| `grant_count` | integer |  | Connections *(calcolato)* |
| `grant_ids` | ⇇ `atrion.oauth.grant` |  | Consents |
| `has_secret` | boolean |  | Secret set *(calcolato)* |
| `last_used_at` | datetime |  | Last token |
| `metadata_fetched_at` | datetime |  | Metadata loaded on |
| `name` | char | sì | Name |
| `redirect_uris` | text |  | Redirect URIs: Exact addresses, one per line. |
| `registration_type` | selection | sì | Origin |
| `scopes` | selection | sì | Scopes |
| `secret_hash` | char |  | Secret (hash) |
| `template_id` | → `atrion.oauth.client.template` |  | Template: Fills in the known redirect URIs of the client. |


### atrion.oauth.client.template

atrion: OAuth client template. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `confidential` | boolean |  | With secret |
| `name` | char | sì | Name |
| `note` | text |  | Note |
| `redirect_uris` | text | sì | Redirect URIs: One address per line. |
| `scopes` | selection | sì | Scopes |
| `sequence` | integer |  | Sequence |


### atrion.oauth.grant

atrion: connected app. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `apikey_id` | integer |  | Access token |
| `client_id` | → `atrion.oauth.client` | sì | App |
| `expires_at` | datetime | sì | Valid until |
| `last_used_at` | datetime |  | Last renewal |
| `previous_hashes` | json |  | Previous Hashes |
| `refresh_token_hash` | char |  | Refresh Token Hash |
| `revoked_at` | datetime |  | Revoked on |
| `scopes` | char | sì | Scopes |
| `state` | selection |  | Status *(calcolato)* |
| `user_id` | → `res.users` | sì | Person |


### atrion.oauth.code

atrion: OAuth authorization code. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `client_id` | → `atrion.oauth.client` | sì | Client |
| `code_challenge` | char | sì | Code Challenge |
| `code_hash` | char | sì | Code Hash |
| `duration_days` | integer | sì | Duration Days |
| `expires_at` | datetime | sì | Expires At |
| `grant_id` | → `atrion.oauth.grant` |  | Grant |
| `redeemed_at` | datetime |  | Redeemed At |
| `redirect_uri` | char | sì | Redirect Uri |
| `scopes` | char | sì | Scopes |
| `user_id` | → `res.users` | sì | User |


### atrion.rate.limit

atrion: rate limit. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `channel` | selection | sì | Interface |
| `limit` | integer | sì | Requests allowed |
| `name` | char | sì | Name |
| `operation_kind` | selection | sì | Requests |
| `subject` | selection | sì | Counted per |
| `user_id` | → `res.users` |  | Only for: Only for this person or the user of this API client. Such a rule replaces the general rules for persons and clients. |
| `window_seconds` | integer | sì | Window (seconds) |


### atrion.idempotency

atrion: idempotency key. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `headers` | json |  | Headers |
| `input_hash` | char | sì | Input hash |
| `key` | char | sì | Key |
| `operation` | char | sì | Operation |
| `response` | json |  | Response |
| `status_code` | integer | sì | Status |
| `user_id` | → `res.users` | sì | User |
