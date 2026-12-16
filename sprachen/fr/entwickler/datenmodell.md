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

atrion: mandat. Module `atrion, atrion_api`, hérite de `atrion.import.mixin`, `mail.activity.mixin`, `mail.thread`.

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

atrion: party. Module `atrion`, hérite de `atrion.import.mixin`, `mail.activity.mixin`, `mail.thread`.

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

atrion: party membership. Module `atrion`, hérite de `atrion.import.mixin`, `mail.thread`.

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

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_communication_ids` | ⇇ `atrion.communication` |  | Communication |
| `atrion_is_party_address` | boolean |  | Address of a community: The address contact of a community party; it is never a member itself. |
| `atrion_managed` | boolean |  | atrion contact: Set by atrion when it uses this contact. atrion screens, REST and MCP show only these. |
| `atrion_membership_ids` | ⇇ `atrion.party.membership` |  | Party memberships |
| `atrion_merged_ids` | ⇇ `atrion.merged.contact` |  | Merged contacts: Duplicates merged into this contact, with the import keys a later import run finds it by. |
| `atrion_name_key` | char |  | Name for duplicate search |
| `atrion_notification_channel_id` | → `atrion.master.notification.channel` |  | Notification channel: How letters and notices reach the contact. |
| `atrion_party_id` | → `atrion.party` |  | Party of this address *(calculé)* |
| `atrion_search_key` | char |  | Search key: Short name to find the contact quickly. |
| `company_type` | selection |  | Type de société: Bascule entre personne et entreprise ; identique à «Est une société». *(calculé)* |
| `industry_id` | → `res.partner.industry` |  | Secteur d'activité: Industry of a company or occupation of a person; maintained in Stammdaten. |
| `is_company` | boolean |  | Est une société: Cochez si ce contact est une société, sinon il s'agit d'un particulier |
| `l10n_ch_academic_title` | char |  | Titre académique: Par exemple Dr ou Prof. |
| `l10n_ch_address_block` | text |  | Bloc d'adresse: Bloc destinataire selon les règles de La Poste Suisse. |
| `l10n_ch_address_block_manual` | boolean |  | Bloc d'adresse saisi manuellement: Conserver le bloc d'adresse tel que saisi; il n'est plus généré. |
| `l10n_ch_address_block_warning` | char |  | Avertissement sur le bloc d'adresse *(calculé)* |
| `l10n_ch_address_type_id` | → `l10n_ch.address.type` |  | Type d'adresse: Enregistré dans le champ type d'Odoo, qu'Odoo utilise pour les adresses de facturation et de livraison. *(calculé)* |
| `l10n_ch_bfs_number` | integer |  | Numéro OFS *(calculé)* |
| `l10n_ch_call_name` | char |  | Nom usuel: Nom sous lequel la personne est connue (eCH-0011 callName). |
| `l10n_ch_canton_of_origin_id` | → `res.country.state` |  | Canton d'origine |
| `l10n_ch_care_of` | char |  | c/o |
| `l10n_ch_commercial_register` | char |  | Numéro du registre du commerce: Par exemple CH-020.3.012.345-6. |
| `l10n_ch_date_end` | date |  | Valable jusqu'au |
| `l10n_ch_date_of_birth` | date |  | Date de naissance |
| `l10n_ch_date_of_death` | date |  | Date de décès |
| `l10n_ch_date_start` | date |  | Valable dès |
| `l10n_ch_employer` | char |  | Employeur |
| `l10n_ch_first_name` | char |  | Prénom |
| `l10n_ch_gender_id` | → `l10n_ch.gender` |  | Sexe |
| `l10n_ch_house_number_suffix` | char |  | Complément du numéro de maison: Par exemple a dans 12a. |
| `l10n_ch_is_swiss` | boolean |  | Citoyen(ne) suisse *(calculé)* |
| `l10n_ch_last_name` | char |  | Nom |
| `l10n_ch_legal_form_id` | → `l10n_ch.legal.form` |  | Forme juridique |
| `l10n_ch_legal_form_registered` | boolean |  | Au registre du commerce: Formes juridiques du groupe 01, inscrites au registre du commerce. *(calculé)* |
| `l10n_ch_letter_salutation` | char |  | Formule d'appel *(calculé)* |
| `l10n_ch_marital_status_id` | → `l10n_ch.marital.status` |  | État civil |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Commune: Commune de l'adresse, d'après le répertoire officiel des localités. |
| `l10n_ch_name_addition` | char |  | Complément de nom: Ligne supplémentaire dans le bloc d'adresse. |
| `l10n_ch_nationality_id` | → `res.country` |  | Nationalité |
| `l10n_ch_place_of_origin` | char |  | Lieu d'origine: Pour les citoyens suisses ; plusieurs séparés par des virgules, le canton d'origine se rapporte au premier. |
| `l10n_ch_po_box` | char |  | Case postale: Numéro de la case postale. |
| `l10n_ch_po_box_only` | boolean |  | Case postale sans numéro |
| `l10n_ch_reported_date` | date |  | Annoncé le: Date à laquelle le changement d'adresse a été annoncé. |
| `l10n_ch_residence_permit_agreement` | selection |  | Autorisation selon l'accord: Sous-catégorie selon eCH-0006 ; vide si inconnue. |
| `l10n_ch_residence_permit_expired` | boolean |  | Autorisation de séjour échue *(calculé)* |
| `l10n_ch_residence_permit_id` | → `l10n_ch.residence.permit` |  | Autorisation de séjour |
| `l10n_ch_residence_permit_until` | date |  | Autorisation de séjour valable jusqu'au |
| `l10n_ch_salutation` | char |  | Civilité *(calculé)* |
| `l10n_ch_uid` | char |  | IDE: Numéro d'identification des entreprises (IDE), CHE-123.456.789. Conservé dans l'identifiant CH_EN. |
| `type` | selection |  | Type d'adresse |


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

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_date_end` | date |  | Valid until |
| `atrion_date_start` | date |  | Valid from |
| `atrion_holder_address` | char |  | Holder address: Address of a different account holder. |
| `atrion_note` | char |  | Note |
| `atrion_usage_id` | → `atrion.master.bank.usage` |  | Usage |
| `l10n_ch_bank_id` | → `l10n_ch.bank` |  | Banque (répertoire): La banque de l'IID dans le répertoire des banques de SIX, déduite de l'IBAN. |
| `l10n_ch_bank_notice` | selection |  | Avis sur la banque |
| `l10n_ch_bank_notice_text` | char |  | Texte de l'avis sur la banque *(calculé)* |
| `l10n_ch_iid` | integer |  | IID: Positions 5 à 9 d'un IBAN suisse ou liechtensteinois. |


## Organisation

La société de gérance est l'unique `res.company` avec `atrion_is_management_company`. Les gérances la divisent en unités. Les équipes (app Autorisations) s'occupent des mandats.

### res.company

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_is_management_company` | boolean |  | Management company: The real estate management firm itself, as opposed to the companies of its mandates. |
| `atrion_mandate_id` | → `atrion.mandate` |  | Mandate: Set for the company of a mandate. |


### atrion.management.unit

atrion: management unit. Module `atrion`, hérite de `atrion.master.mixin`.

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

atrion: team. Module `atrion`, hérite de `atrion.import.mixin`.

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

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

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
| `atrion.master.bank.usage` | bank account usage | non, verrouillée |
| `atrion.master.communication.type` | communication type | non, verrouillée |
| `atrion.master.community.type` | kind of community | non, verrouillée |
| `atrion.master.management.scope` | kind of management | non, verrouillée |
| `atrion.master.mandate.state` | mandate status | non, verrouillée |
| `atrion.master.mandate.type` | mandate type | non, verrouillée |
| `atrion.master.membership.end.reason` | membership end reason | non, verrouillée |
| `atrion.master.membership.role` | membership role | non, verrouillée |
| `atrion.master.notification.channel` | notification channel | non, verrouillée |
| `atrion.master.party.type` | party type | non, verrouillée |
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

## Registres suisses

Les répertoires officiels des modules `l10n_ch_locality` (numéros postaux de swisstopo, communes et districts de l'OFS) et `l10n_ch_bank_master` (répertoire des banques de SIX). Une exécution mensuelle les compare à la source et écrit un journal ; rien n'est supprimé, les entrées disparues sont archivées. Les contacts renvoient à leur commune via `l10n_ch_municipality_id`, les comptes bancaires au répertoire des banques via `l10n_ch_bank_id`.

### res.city

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `l10n_ch_additional_number` | char |  | Chiffre complémentaire: Deux chiffres qui distinguent les localités ayant le même numéro postal. |
| `l10n_ch_bfs_number` | integer |  | Numéro OFS: Commune ayant la plus grande part des adresses de la localité. |
| `l10n_ch_changed_on` | date |  | Dernière modification: Date de la mise à jour qui a modifié en dernier une valeur de la source. |
| `l10n_ch_coord_e` | float |  | Est (MN95) |
| `l10n_ch_coord_n` | float |  | Nord (MN95) |
| `l10n_ch_language` | selection |  | Langue |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Commune |
| `l10n_ch_municipality_ids` | ⇄ `l10n_ch.municipality` |  | Toutes les communes: Toutes les communes sur lesquelles s'étend la localité. |
| `l10n_ch_run_id` | → `l10n_ch.locality.run` |  | Dernière mise à jour |
| `l10n_ch_source` | selection |  | Source: swisstopo : tenue à jour par la mise à jour mensuelle. Manuel : jamais archivée par celle-ci. |
| `l10n_ch_valid_from` | date |  | Valable dès |
| `l10n_ch_valid_to` | date |  | Valable jusqu'au |
| `l10n_ch_zip6` | char |  | NPA6: Numéro postal et chiffre complémentaire, p. ex. 8000-00. |
| `l10n_ch_zip_id` | integer |  | ZIP_ID: Clé de la localité auprès de la Poste et de swisstopo ; l'import s'y réfère. |


### l10n_ch.municipality

Commune (Suisse). Module `l10n_ch_locality`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `bfs_number` | integer | oui | Numéro OFS |
| `city_ids` | ⇇ `res.city` |  | Localités |
| `district_id` | → `l10n_ch.district` |  | District |
| `historical_code` | integer | oui | Numéro historique: Clé de la commune dans la liste officielle des communes ; change à chaque mutation. |
| `mutation_number` | integer |  | Numéro de mutation: Numéro de la mutation de l'Office fédéral de la statistique qui a mis fin à cette commune. |
| `name` | char | oui | Nom |
| `predecessor_ids` | ⇇ `l10n_ch.municipality` |  | Prédécesseurs |
| `run_id` | → `l10n_ch.locality.run` |  | Dernière mise à jour |
| `short_name` | char |  | Nom abrégé |
| `state_id` | → `res.country.state` |  | Canton |
| `successor_id` | → `l10n_ch.municipality` |  | Successeur: Commune qui succède à celle-ci après une fusion ou une autre mutation. |
| `valid_from` | date |  | Valable dès |
| `valid_to` | date |  | Valable jusqu'au |


### l10n_ch.district

District (Suisse). Module `l10n_ch_locality`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `bfs_number` | integer | oui | Numéro OFS |
| `historical_code` | integer | oui | Numéro historique: Clé du district dans la liste officielle des communes ; change à chaque mutation. |
| `municipality_ids` | ⇇ `l10n_ch.municipality` |  | Communes |
| `name` | char | oui | Nom |
| `run_id` | → `l10n_ch.locality.run` |  | Dernière mise à jour |
| `short_name` | char |  | Nom abrégé |
| `state_id` | → `res.country.state` |  | Canton |
| `valid_from` | date |  | Valable dès |
| `valid_to` | date |  | Valable jusqu'au |


### res.country.state

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `l10n_ch_bfs_number` | integer |  | Numéro OFS du canton: Numéro du canton dans la liste officielle des communes de l'Office fédéral de la statistique, p. ex. 1 pour Zurich. |


### l10n_ch.locality.run

Mise à jour des localités ou communes suisses. Module `l10n_ch_locality`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `count_archived` | integer |  | Plus valable |
| `count_created` | integer |  | Nouveaux |
| `count_partners` | integer |  | Contacts corrigés |
| `count_reactivated` | integer |  | De nouveau valables |
| `count_read` | integer |  | Lues |
| `count_unchanged` | integer |  | Inchangés |
| `count_updated` | integer |  | Modifiés |
| `data_date` | date |  | État des données au |
| `file_hash` | char |  | SHA-256 |
| `file_name` | char |  | Fichier |
| `file_size` | integer |  | Octets |
| `finished_at` | datetime |  | Terminé le |
| `message` | text |  | Message |
| `mutations_url` | char |  | Source des mutations |
| `register` | selection | oui | Registre |
| `source_url` | char |  | Source |
| `started_at` | datetime | oui | Démarrée |
| `state` | selection | oui | Statut |
| `trigger` | selection | oui | Déclencheur |
| `unchanged_file` | boolean |  | Même fichier que la dernière fois |
| `user_id` | → `res.users` |  | Démarrée par |


### l10n_ch.bank

Entrée du répertoire des banques (IID). Module `l10n_ch_bank_master`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `account_count` | integer |  | Nombre de comptes *(calculé)* |
| `account_ids` | ⇇ `res.partner.bank` |  | Comptes bancaires |
| `active` | boolean |  | Actif |
| `bic` | char |  | BIC |
| `building_number` | char |  | Numéro |
| `changed_on` | date |  | Modifié le |
| `city` | char |  | Localité |
| `concatenated` | boolean |  | Fusionnée |
| `country_id` | → `res.country` |  | Pays |
| `eurosic` | boolean |  | euroSIC |
| `headquarters_id` | → `l10n_ch.bank` |  | Siège principal |
| `headquarters_iid` | integer |  | IID du siège principal |
| `iid` | integer | oui | IID: Identification de l'institution (anciennement numéro de clearing), positions 5 à 9 de l'IBAN. |
| `iid_code` | char |  | IID (5 chiffres) |
| `iid_type` | selection |  | Type |
| `in_liquidation` | boolean |  | En liquidation |
| `ip_chf` | boolean |  | Paiements instantanés CHF |
| `is_qr_iid` | boolean |  | QR-IID: Les IID 30000 à 31999 sont des QR-IID : des QR-IBAN uniquement pour les factures QR avec référence QR. |
| `lsv_chf` | boolean |  | LSV+/BDD CHF |
| `lsv_eur` | boolean |  | LSV+/BDD EUR |
| `name` | char |  | Nom |
| `qr_iid_bank_id` | → `l10n_ch.bank` |  | QR-IID de: Pour un QR-IID : la banque à laquelle il est attribué. |
| `qr_iid_bank_iid` | integer |  | QR-IID attribué à l'IID |
| `rtgs_chf` | boolean |  | Paiements clients RTGS CHF |
| `run_id` | → `l10n_ch.bank.run` |  | Dernière mise à jour |
| `sic` | boolean |  | SIC |
| `sic_iid` | char |  | IID SIC |
| `street` | char |  | Rue |
| `successor_id` | → `l10n_ch.bank` |  | Successeur |
| `successor_iid` | integer |  | IID successeur |
| `valid_from` | date |  | Valable dès |
| `valid_to` | date |  | Valable jusqu'au |
| `zip` | char |  | NPA |


### l10n_ch.bank.run

Mise à jour du répertoire des banques. Module `l10n_ch_bank_master`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `count_accounts` | integer |  | Comptes bancaires liés |
| `count_archived` | integer |  | Plus valable |
| `count_created` | integer |  | Nouveaux |
| `count_merged` | integer |  | Fusionnée |
| `count_reactivated` | integer |  | De nouveau valables |
| `count_read` | integer |  | Lues |
| `count_unchanged` | integer |  | Inchangés |
| `count_updated` | integer |  | Modifiés |
| `data_date` | date |  | État des données au |
| `file_hash` | char |  | SHA-256 |
| `file_name` | char |  | Fichier |
| `file_size` | integer |  | Octets |
| `finished_at` | datetime |  | Terminé le |
| `message` | text |  | Message |
| `register` | selection | oui | Registre |
| `source_url` | char |  | Source |
| `started_at` | datetime | oui | Démarrée |
| `state` | selection | oui | Statut |
| `trigger` | selection | oui | Déclencheur |
| `unchanged_file` | boolean |  | Même fichier que la dernière fois |
| `user_id` | → `res.users` |  | Démarrée par |


## Interface

Les modèles de l'app atrion API pour les clients, les clés, OAuth et les limites. Pour l'utilisation, voir [API](../api/index.md) et [MCP](../mcp/index.md).

### atrion.api.client

atrion : client API. Module `atrion_api`, hérite de `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `access` | selection | oui | Accès: Lecture seule : uniquement les opérations qui ne modifient rien, avec des clés en lecture seule. |
| `active` | boolean |  | Actif |
| `all_mandates` | boolean |  | Tous les mandats: Tous les mandats, y compris ceux créés ultérieurement (reprise et exploitation). |
| `code` | char | oui | Nom court: 3 à 32 caractères : lettres minuscules, chiffres et traits d'union, p. ex. abacus-export. |
| `expires_at` | date | oui | Client valable jusqu'au: Au maximum un an à l'avance. Ensuite, le client est désactivé et ses clés sont supprimées. |
| `expires_soon` | boolean |  | Expire bientôt *(calculé)* |
| `expiry_reminded` | boolean |  | Rappel d'expiration envoyé |
| `key_count` | integer |  | Clés actives *(calculé)* |
| `key_ids` | ⇇ `atrion.api.client.key` |  | Clés |
| `mandate_count` | integer |  | Nombre de mandats *(calculé)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandats: Les mandats que le client peut voir. Vide : aucun. |
| `oauth_client_id` | char |  | ID client OAuth *(calculé)* |
| `oauth_client_ids` | ⇇ `atrion.oauth.client` |  | Accès OAuth |
| `oauth_scopes` | selection | oui | Portées OAuth: Ce à quoi donnent accès les jetons obtenus via client_credentials. |
| `purpose` | text | oui | Objet |
| `responsible_id` | → `res.users` | oui | Responsable API |
| `user_id` | → `res.users` | oui | Utilisateur technique |


### atrion.api.client.key

atrion : clé d'un client API. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `client_id` | → `atrion.api.client` |  | Client API |
| `expiration_date` | datetime |  | Valable jusqu'au |
| `name` | char |  | Nom |
| `scope` | char |  | Portée |


### atrion.oauth.client

atrion : client OAuth. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif: Inactif : aucun nouveau jeton. |
| `api_client_id` | → `atrion.api.client` |  | Client API |
| `client_id` | char | oui | ID client |
| `client_uri` | char |  | Site web |
| `confidential` | boolean |  | Avec secret: Le client s'authentifie avec un secret (client_secret_post ou client_secret_basic) ; sans secret, il s'agit d'un client public avec PKCE. |
| `grant_count` | integer |  | Connexions *(calculé)* |
| `grant_ids` | ⇇ `atrion.oauth.grant` |  | Consentements |
| `has_secret` | boolean |  | Secret défini *(calculé)* |
| `last_used_at` | datetime |  | Dernier jeton |
| `metadata_fetched_at` | datetime |  | Métadonnées chargées le |
| `name` | char | oui | Nom |
| `redirect_uris` | text |  | URI de redirection: Adresses exactes, une par ligne. |
| `registration_type` | selection | oui | Origine |
| `scopes` | selection | oui | Portées |
| `secret_hash` | char |  | Secret (hash) |
| `template_id` | → `atrion.oauth.client.template` |  | Modèle: Remplit les URI de redirection connues du client. |


### atrion.oauth.client.template

atrion : modèle de client OAuth. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `confidential` | boolean |  | Avec secret |
| `name` | char | oui | Nom |
| `note` | text |  | Remarque |
| `redirect_uris` | text | oui | URI de redirection: Une adresse par ligne. |
| `scopes` | selection | oui | Portées |
| `sequence` | integer |  | Séquence |


### atrion.oauth.grant

atrion : application connectée. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `apikey_id` | integer |  | Jeton d'accès |
| `client_id` | → `atrion.oauth.client` | oui | Application |
| `expires_at` | datetime | oui | Valable jusqu'au |
| `last_used_at` | datetime |  | Dernier renouvellement |
| `previous_hashes` | json |  | Hashs précédents |
| `refresh_token_hash` | char |  | Hash du jeton de rafraîchissement |
| `revoked_at` | datetime |  | Révoqué le |
| `scopes` | char | oui | Portées |
| `state` | selection |  | Statut *(calculé)* |
| `user_id` | → `res.users` | oui | Personne |


### atrion.oauth.code

atrion : code d'autorisation OAuth. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `client_id` | → `atrion.oauth.client` | oui | Client |
| `code_challenge` | char | oui | Code challenge |
| `code_hash` | char | oui | Hash du code |
| `duration_days` | integer | oui | Durée en jours |
| `expires_at` | datetime | oui | Expire le |
| `grant_id` | → `atrion.oauth.grant` |  | Consentement |
| `redeemed_at` | datetime |  | Utilisé le |
| `redirect_uri` | char | oui | URI de redirection |
| `scopes` | char | oui | Portées |
| `user_id` | → `res.users` | oui | Utilisateur |


### atrion.rate.limit

atrion : limite de requêtes. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `channel` | selection | oui | Interface |
| `limit` | integer | oui | Requêtes autorisées |
| `name` | char | oui | Nom |
| `operation_kind` | selection | oui | Requêtes |
| `subject` | selection | oui | Compté par |
| `user_id` | → `res.users` |  | Uniquement pour: Uniquement pour cette personne ou l'utilisateur de ce client API. Une telle règle remplace les règles générales pour les personnes et les clients. |
| `window_seconds` | integer | oui | Fenêtre (secondes) |


### atrion.idempotency

atrion : clé d'idempotence. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `headers` | json |  | En-têtes |
| `input_hash` | char | oui | Hash de l'entrée |
| `key` | char | oui | Clé |
| `operation` | char | oui | Opération |
| `response` | json |  | Réponse |
| `status_code` | integer | oui | Statut |
| `user_id` | → `res.users` | oui | Utilisateur |
