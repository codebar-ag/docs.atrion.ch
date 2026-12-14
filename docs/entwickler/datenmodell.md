---
description: "Das Datenmodell von atrion: Mandate, Parteien, Kontakte, Stammdaten und Schnittstelle mit allen Feldern, erzeugt aus dem Code."
---

<!-- Erzeugt von scripts/gen_datenmodell.py aus docs/entwickler/datenmodell.json, bitte nicht von Hand ändern. -->

# Datenmodell

Die Modelle, die atrion zu Odoo hinzufügt, mit allen eigenen Feldern. Felder von Odoo selbst stehen nicht hier. Wie atrion auf Odoo aufbaut, steht unter [atrion und Odoo](aufbau.md).

## Überblick

Die wichtigsten Verweise (`many2one`). Mandat ist `atrion.mandate`, Partei `atrion.party`, Mitgliedschaft `atrion.party.membership`, Kontakt `res.partner`, Firma `res.company`, Verwaltung `atrion.master.management.unit`. Ein Mandat hat als Rechtsträger entweder einen Kontakt oder eine Partei.

```mermaid
erDiagram
    Mandat }o--|| Firma : "eigene Firma"
    Mandat }o--|| Verwaltung : "Verwaltung"
    Mandat }o--o| Kontakt : "Rechtsträger"
    Mandat }o--o| Partei : "Rechtsträger"
    Partei }o--|| Kontakt : "Adresse"
    Mitgliedschaft }o--|| Partei : "Partei"
    Mitgliedschaft }o--|| Kontakt : "Mitglied"
    Kommunikation }o--|| Kontakt : "Kontakt"
    Verwaltung }o--|| Firma : "Verwaltungsfirma"
    Mandat }o--o| Team : "Team"
```

**Importschlüssel.** Jedes fachliche Modell erbt `atrion.import.mixin` mit `import_source`, `import_internal_key`, `import_reference`, `import_date` und `import_run_id`. Bei `res.partner` und `res.partner.bank` heissen sie `atrion_import_…`. Die Tabellen unten lassen sie weg.

## Mandate

Ein Mandat ist eine verwaltete Liegenschaft. Jedes Mandat hat seine eigene Odoo-Firma (`res.company`) für die Buchhaltung.

### atrion.mandate

atrion: mandate. Modul `atrion, atrion_api, atrion_permissions`, erbt `atrion.api.mixin`, `atrion.import.mixin`, `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Active |
| `company_id` | → `res.company` | ja | Company |
| `date_end` | date |  | End of management |
| `date_start` | date | ja | Start of management |
| `lang` | selection | ja | Language |
| `legal_owner_contact_id` | → `res.partner` |  | Legal owner (contact) |
| `legal_owner_membership_ids` | ⇇ `atrion.party.membership` |  | Members of the party *(berechnet)* |
| `legal_owner_partner_id` | → `res.partner` |  | Owner address: The contact itself, or the address contact of the party; it is the address of the company. |
| `legal_owner_party_id` | → `atrion.party` |  | Legal owner (party) |
| `legal_owner_type` | selection | ja | Legal owner is a |
| `management_company_id` | → `res.company` | ja | Managed by |
| `management_scope_id` | → `atrion.master.management.scope` | ja | Kind of management |
| `management_unit_id` | → `atrion.management.unit` | ja | Management unit |
| `mandate_type_id` | → `atrion.master.mandate.type` | ja | Mandate type |
| `number` | char | ja | Number |
| `opened_at` | datetime |  | Opened at |
| `opened_by_id` | → `res.users` |  | Opened by |
| `opened_channel` | selection |  | Opened through |
| `retention_years` | integer | ja | Retention (years): At least 10 years (Swiss Code of Obligations, art. 958f). |
| `state_code` | char |  | Status code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(berechnet)* |
| `state_id` | → `atrion.master.mandate.state` | ja | Status |
| `team_id` | → `atrion.team` |  | Team: The team that looks after this mandate. |
| `termination_date` | date |  | Terminated on |
| `termination_reason_id` | → `atrion.master.termination.reason` |  | Termination reason |
| `vat_option` | boolean |  | Opted for VAT |


## Parteien und Mitgliedschaften

Eine Partei ist eine Person, eine Firma oder eine Gemeinschaft (etwa eine Erbengemeinschaft). Ihre Mitglieder sind Kontakte mit Rolle, Anteil und Zeitraum.

### atrion.party

atrion: party. Modul `atrion`, erbt `atrion.api.mixin`, `atrion.import.mixin`, `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Active |
| `community_type_id` | → `atrion.master.community.type` |  | Kind of community |
| `member_ids` | ⇄ `res.partner` |  | Current members *(berechnet)* |
| `membership_ids` | ⇇ `atrion.party.membership` |  | Memberships |
| `number` | char |  | Number: Given from the sequence atrion.party.number when the party is created. |
| `partner_id` | → `res.partner` | ja | Address: Letters and invoices go to this contact. For a person or company it is the contact itself. |
| `party_letter_salutation` | char |  | Party letter salutation *(berechnet)* |
| `party_salutation` | char |  | Party salutation *(berechnet)* |
| `party_type_code` | char |  | Type code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(berechnet)* |
| `party_type_id` | → `atrion.master.party.type` | ja | Type |


### atrion.party.membership

atrion: party membership. Modul `atrion`, erbt `atrion.api.mixin`, `atrion.import.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Active |
| `contact_id` | → `res.partner` | ja | Member |
| `correction_note` | text |  | Correction note |
| `date_end` | date |  | Member until |
| `date_start` | date | ja | Member from |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | End reason |
| `is_current` | boolean |  | Current *(berechnet)* |
| `party_id` | → `atrion.party` | ja | Party |
| `role_id` | → `atrion.master.membership.role` | ja | Role |
| `share` | float |  | Share: Fraction between 0 and 1, for example a co-ownership quota. |


## Kontakte

Kontakte sind Odoos `res.partner`. atrion fügt Felder mit dem Präfix `atrion_` hinzu und führt Kommunikationswege in einem eigenen Modell.

### res.partner

Modell von Odoo. Hier nur die Felder, die atrion hinzufügt oder ändert.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `atrion_academic_title` | char |  | Academic title: For example Dr. or Prof. |
| `atrion_address_block` | text |  | Address block: Recipient block by Swiss postal standard. |
| `atrion_address_block_manual` | boolean |  | Address block by hand: Keep the address block as typed; it is no longer generated. |
| `atrion_address_type_id` | → `atrion.master.address.type` |  | Address type: Kept in Odoo's own field type, which Odoo uses for invoice and delivery addresses. *(berechnet)* |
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
| `atrion_letter_salutation` | char |  | Letter salutation *(berechnet)* |
| `atrion_managed` | boolean |  | atrion contact: Set by atrion when it uses this contact. atrion screens, REST and MCP show only these. |
| `atrion_marital_status_id` | → `atrion.master.marital.status` |  | Marital status |
| `atrion_membership_ids` | ⇇ `atrion.party.membership` |  | Party memberships |
| `atrion_name_addition` | char |  | Name addition: Extra line in the address block. |
| `atrion_name_key` | char |  | Name for duplicate search |
| `atrion_nationality_id` | → `res.country` |  | Nationality |
| `atrion_nickname` | char |  | Nickname |
| `atrion_notification_channel_id` | → `atrion.master.notification.channel` |  | Notification channel: How letters and notices reach the contact. |
| `atrion_party_id` | → `atrion.party` |  | Party of this address *(berechnet)* |
| `atrion_place_of_origin` | char |  | Place of origin |
| `atrion_po_box` | char |  | PO box |
| `atrion_reported_date` | date |  | Reported on: When the change of address was reported. |
| `atrion_residence_permit_id` | → `atrion.master.residence.permit` |  | Residence permit |
| `atrion_residence_permit_until` | date |  | Residence permit until |
| `atrion_salutation` | char |  | Salutation *(berechnet)* |
| `atrion_search_key` | char |  | Search key: Short name to find the contact quickly. |
| `company_type` | selection |  | Company Type: Switch between a person and a company; the same as "Is a Company". *(berechnet)* |
| `is_company` | boolean |  | Is a Company: Check if the contact is a company, otherwise it is a person |
| `type` | selection |  | Address Type |


### atrion.communication

atrion: communication. Modul `atrion`, erbt `atrion.import.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Active |
| `communication_type_code` | char |  | Type code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(berechnet)* |
| `communication_type_id` | → `atrion.master.communication.type` | ja | Type |
| `is_default` | boolean |  | Default: Default of its type; phone and email go to the contact. |
| `note` | char |  | Note: For example: only in the evening. |
| `partner_id` | → `res.partner` | ja | Contact |
| `sequence` | integer |  | Sequence |
| `value` | char | ja | Value |


### res.partner.bank

Modell von Odoo. Hier nur die Felder, die atrion hinzufügt oder ändert.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `atrion_date_end` | date |  | Valid until |
| `atrion_date_start` | date |  | Valid from |
| `atrion_holder_address` | char |  | Holder address: Address of a different account holder. |
| `atrion_note` | char |  | Note |
| `atrion_usage_id` | → `atrion.master.bank.usage` |  | Usage |


## Organisation

Die Verwaltungsfirma ist die eine `res.company` mit `atrion_is_management_company`. Verwaltungen teilen sie in Einheiten. Teams (App Berechtigungen) betreuen Mandate.

### res.company

Modell von Odoo. Hier nur die Felder, die atrion hinzufügt oder ändert.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `atrion_is_management_company` | boolean |  | Management company: The real estate management firm itself, as opposed to the companies of its mandates. |
| `atrion_mandate_id` | → `atrion.mandate` |  | Mandate: Set for the company of a mandate. |


### atrion.management.unit

atrion: management unit. Modul `atrion, atrion_permissions`, erbt `atrion.master.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Active |
| `code` | char | ja | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(berechnet)* |
| `management_company_id` | → `res.company` | ja | Management company |
| `name` | char | ja | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(berechnet)* |
| `partner_id` | → `res.partner` |  | Address: Address and sender of letters from this unit. |
| `sequence` | integer |  | Sequence |
| `team_ids` | ⇄ `atrion.team` |  | Teams: The teams that work for this management unit. |
| `user_ids` | ⇄ `res.users` |  | Users: atrion Users who see the mandates of this management unit. |


### atrion.team

atrion: team. Modul `atrion_permissions`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Active |
| `clerk_user_id` | → `res.users` |  | Clerk |
| `code` | char |  | Code: Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `email` | char |  | E-mail |
| `management_unit_ids` | ⇄ `atrion.management.unit` |  | Management units: The management units the team works for. |
| `mandate_count` | integer |  | Number of mandates *(berechnet)* |
| `mandate_ids` | ⇇ `atrion.mandate` |  | Mandates |
| `member_ids` | ⇄ `res.users` |  | Members |
| `name` | char | ja | Name |
| `phone` | char |  | Phone |
| `responsible_user_id` | → `res.users` |  | Responsible |
| `sequence` | integer |  | Sequence |


### res.users

Modell von Odoo. Hier nur die Felder, die atrion hinzufügt oder ändert.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `atrion_management_unit_ids` | ⇄ `atrion.management.unit` |  | Management units: An atrion User sees the mandates of these management units only. |
| `atrion_team_ids` | ⇄ `atrion.team` |  | Teams: The teams the user is a member of. |


## Import

Ein Importlauf fasst alle Schreibvorgänge einer Übernahme aus einem Vorsystem zusammen und lässt sich rückgängig machen.

### atrion.import.run

atrion: import run. Modul `atrion`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `date_end` | datetime |  | Finished |
| `date_start` | datetime | ja | Started |
| `kind` | selection | ja | Kind |
| `report` | json |  | Report: Counts per kind of data; no values of records. |
| `source` | selection | ja | Import source |
| `state` | selection | ja | Status |
| `user_id` | → `res.users` | ja | Started by |


## Stammdaten

Alle Auswahllisten haben dieselben Felder aus `atrion.master.mixin`. Gesperrte Listen (`atrion.master.locked.mixin`) kommen mit atrion und lassen sich nicht ändern; Programme verweisen auf ihre Werte über `code`.

| Modell | Beschreibung | Pflegbar |
|---|---|---|
| `atrion.master.address.type` | address type | nein, gesperrt |
| `atrion.master.bank.usage` | bank account usage | nein, gesperrt |
| `atrion.master.communication.type` | communication type | nein, gesperrt |
| `atrion.master.community.type` | kind of community | nein, gesperrt |
| `atrion.master.gender` | gender | nein, gesperrt |
| `atrion.master.industry` | industry or occupation | ja |
| `atrion.master.legal.form` | legal form | nein, gesperrt |
| `atrion.master.management.scope` | kind of management | nein, gesperrt |
| `atrion.master.mandate.state` | mandate status | nein, gesperrt |
| `atrion.master.mandate.type` | mandate type | nein, gesperrt |
| `atrion.master.marital.status` | marital status | nein, gesperrt |
| `atrion.master.membership.end.reason` | membership end reason | nein, gesperrt |
| `atrion.master.membership.role` | membership role | nein, gesperrt |
| `atrion.master.notification.channel` | notification channel | nein, gesperrt |
| `atrion.master.party.type` | party type | nein, gesperrt |
| `atrion.master.residence.permit` | residence permit | nein, gesperrt |
| `atrion.master.termination.reason` | termination reason | nein, gesperrt |

Gemeinsame Felder:

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Active |
| `code` | char | ja | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(berechnet)* |
| `name` | char | ja | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(berechnet)* |
| `sequence` | integer |  | Sequence |

## Schnittstelle

Die Modelle der App atrion API für Clients, Schlüssel, OAuth und Grenzen. Zur Nutzung siehe [API](../api/index.md) und [MCP](../mcp/index.md).

### atrion.api.client

atrion: API client. Modul `atrion_api`, erbt `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `access` | selection | ja | Access: Read only: only operations that change nothing, with read-only keys. |
| `active` | boolean |  | Active |
| `all_mandates` | boolean |  | All mandates: All mandates, also the ones created later (onboarding and operation). |
| `code` | char | ja | Short name: 3 to 32 characters: lowercase letters, digits and hyphens, e.g. abacus-export. |
| `expires_at` | date | ja | Valid until: At most one year ahead. Afterwards the client is deactivated and its keys deleted. |
| `expires_soon` | boolean |  | Expires Soon *(berechnet)* |
| `expiry_reminded` | boolean |  | Expiry reminded |
| `key_count` | integer |  | Active keys *(berechnet)* |
| `key_ids` | ⇇ `atrion.api.client.key` |  | Keys |
| `mandate_count` | integer |  | Number of mandates *(berechnet)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandates: The mandates the client may see. Empty: none. |
| `oauth_client_id` | char |  | OAuth client ID *(berechnet)* |
| `oauth_client_ids` | ⇇ `atrion.oauth.client` |  | OAuth access |
| `oauth_scopes` | selection | ja | OAuth scopes: What tokens from client_credentials are valid for. |
| `purpose` | text | ja | Purpose |
| `responsible_id` | → `res.users` | ja | Responsible |
| `user_id` | → `res.users` | ja | Technical user |


### atrion.api.client.key

atrion: key of an API client. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `client_id` | → `atrion.api.client` |  | API client |
| `expiration_date` | datetime |  | Valid until |
| `name` | char |  | Name |
| `scope` | char |  | Scope |


### atrion.oauth.client

atrion: OAuth client. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Active: Inactive: no new tokens. |
| `api_client_id` | → `atrion.api.client` |  | API client |
| `client_id` | char | ja | Client ID |
| `client_uri` | char |  | Website |
| `confidential` | boolean |  | With secret: The client authenticates with a secret (client_secret_post or client_secret_basic); without, it is a public client with PKCE. |
| `grant_count` | integer |  | Connections *(berechnet)* |
| `grant_ids` | ⇇ `atrion.oauth.grant` |  | Consents |
| `has_secret` | boolean |  | Secret set *(berechnet)* |
| `last_used_at` | datetime |  | Last token |
| `metadata_fetched_at` | datetime |  | Metadata loaded on |
| `name` | char | ja | Name |
| `redirect_uris` | text |  | Redirect URIs: Exact addresses, one per line. |
| `registration_type` | selection | ja | Origin |
| `scopes` | selection | ja | Scopes |
| `secret_hash` | char |  | Secret (hash) |
| `template_id` | → `atrion.oauth.client.template` |  | Template: Fills in the known redirect URIs of the client. |


### atrion.oauth.client.template

atrion: OAuth client template. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `confidential` | boolean |  | With secret |
| `name` | char | ja | Name |
| `note` | text |  | Note |
| `redirect_uris` | text | ja | Redirect URIs: One address per line. |
| `scopes` | selection | ja | Scopes |
| `sequence` | integer |  | Sequence |


### atrion.oauth.grant

atrion: connected app. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `apikey_id` | integer |  | Access token |
| `client_id` | → `atrion.oauth.client` | ja | App |
| `expires_at` | datetime | ja | Valid until |
| `last_used_at` | datetime |  | Last renewal |
| `previous_hashes` | json |  | Previous Hashes |
| `refresh_token_hash` | char |  | Refresh Token Hash |
| `revoked_at` | datetime |  | Revoked on |
| `scopes` | char | ja | Scopes |
| `state` | selection |  | Status *(berechnet)* |
| `user_id` | → `res.users` | ja | Person |


### atrion.oauth.code

atrion: OAuth authorization code. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `client_id` | → `atrion.oauth.client` | ja | Client |
| `code_challenge` | char | ja | Code Challenge |
| `code_hash` | char | ja | Code Hash |
| `duration_days` | integer | ja | Duration Days |
| `expires_at` | datetime | ja | Expires At |
| `grant_id` | → `atrion.oauth.grant` |  | Grant |
| `redeemed_at` | datetime |  | Redeemed At |
| `redirect_uri` | char | ja | Redirect Uri |
| `scopes` | char | ja | Scopes |
| `user_id` | → `res.users` | ja | User |


### atrion.rate.limit

atrion: rate limit. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Active |
| `channel` | selection | ja | Interface |
| `limit` | integer | ja | Requests allowed |
| `name` | char | ja | Name |
| `operation_kind` | selection | ja | Requests |
| `subject` | selection | ja | Counted per |
| `user_id` | → `res.users` |  | Only for: Only for this person or the user of this API client. Such a rule replaces the general rules for persons and clients. |
| `window_seconds` | integer | ja | Window (seconds) |


### atrion.idempotency

atrion: idempotency key. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `headers` | json |  | Headers |
| `input_hash` | char | ja | Input hash |
| `key` | char | ja | Key |
| `operation` | char | ja | Operation |
| `response` | json |  | Response |
| `status_code` | integer | ja | Status |
| `user_id` | → `res.users` | ja | User |
