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

atrion: mandat. Module `atrion, atrion_api`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `company_id` | → `res.company` | oui | Entreprise |
| `date_end` | date |  | Fin de la gérance |
| `date_start` | date | oui | Début de la gérance |
| `lang` | selection | oui | Langue |
| `legal_owner_contact_pick_id` | → `res.partner` |  | Ou choisir un contact: Une personne ou une entreprise : atrion utilise sa partie ou la crée à l'enregistrement. *(calculé)* |
| `legal_owner_membership_ids` | ⇇ `atrion.party.membership` |  | Membres de la partie *(calculé)* |
| `legal_owner_partner_id` | → `res.partner` |  | Adresse du titulaire: Le contact d'adresse de la partie ; c'est l'adresse de l'entreprise. |
| `legal_owner_party_id` | → `atrion.party` |  | Titulaire: Toujours une partie : une personne, une entreprise ou une communauté. Un contact choisi comme titulaire reçoit sa propre partie. |
| `management_company_id` | → `res.company` | oui | Géré par |
| `management_scope_id` | → `atrion.master.management.scope` | oui | Type de gérance |
| `management_unit_id` | → `atrion.management.unit` | oui | Gérance |
| `mandate_type_id` | → `atrion.master.mandate.type` | oui | Type de mandat |
| `number` | char | oui | Numéro |
| `opened_at` | datetime |  | Ouvert le |
| `opened_by_id` | → `res.users` |  | Ouvert par |
| `opened_channel` | selection |  | Ouvert via |
| `property_count` | integer |  | Nombre d'immeubles *(calculé)* |
| `property_ids` | ⇇ `atrion.property` |  | Propriétés |
| `retention_years` | integer | oui | Conservation (années): Au moins 10 ans (CO art. 958f). |
| `state_code` | char |  | Code du statut: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. *(calculé)* |
| `state_id` | → `atrion.master.mandate.state` | oui | Statut |
| `team_id` | → `atrion.team` |  | Équipe: L'équipe qui s'occupe de ce mandat. |
| `termination_date` | date |  | Résilié le |
| `termination_reason_id` | → `atrion.master.termination.reason` |  | Motif de résiliation |
| `unit_count` | integer |  | Nombre d'objets *(calculé)* |
| `vacancy_count` | integer |  | Objets vacants: Objets vacants aujourd'hui pour un motif compté dans le taux de vacance. *(calculé)* |
| `vat_liable` | boolean |  | Assujetti à la TVA: La comptabilité du mandat est inscrite au registre TVA, avec le numéro TVA de la société du mandat. |
| `vat_liable_start` | date |  | Assujetti à la TVA dès le |
| `vat_option` | boolean |  | Option TVA: Valeur par défaut pour les nouveaux immeubles du mandat : option TVA dès le début de leur gérance. L'option elle-même est tenue par immeuble (#129). |


## Parties et affiliations

Une partie est une personne, une entreprise ou une communauté (par exemple une communauté héréditaire). Ses membres sont des contacts avec rôle, part et période.

### atrion.party

atrion: partie. Module `atrion`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `community_default_role_id` | → `atrion.master.membership.role` |  | Rôle par défaut des membres: Rôle qu'un nouveau membre reçoit si aucun autre n'est indiqué. *(calculé)* |
| `community_name_rule` | selection |  | Règle de nom: Comment atrion forme le nom d'une communauté de ce type à partir de ses membres actuels. *(calculé)* |
| `community_type_id` | → `atrion.master.community.type` |  | Type de communauté |
| `decedent_id` | → `res.partner` |  | Personne décédée: Pour une hoirie : la personne décédée dont elle gère la succession. La communauté porte son nom. |
| `member_ids` | ⇄ `res.partner` |  | Membres actuels *(calculé)* |
| `membership_ids` | ⇇ `atrion.party.membership` |  | Affiliations |
| `number` | char |  | Numéro: Attribué à partir de la séquence atrion.party.number lors de la création de la partie. |
| `ownership_ids` | ⇇ `atrion.property.ownership` |  | Propriété |
| `partner_id` | → `res.partner` | oui | Adresse: Les lettres et les factures sont envoyées à ce contact. Pour une personne ou une entreprise, il s'agit du contact lui-même. |
| `party_letter_salutation` | char |  | Formule d'appel de la partie *(calculé)* |
| `party_salutation` | char |  | Civilité de la partie *(calculé)* |
| `party_type_code` | char |  | Code du type: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. *(calculé)* |
| `party_type_id` | → `atrion.master.party.type` | oui | Type |


### atrion.party.membership

atrion: affiliation. Module `atrion`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `contact_id` | → `res.partner` | oui | Membre |
| `correction_note` | text |  | Note de correction |
| `date_end` | date |  | Membre jusqu'au: Dernier jour de validité ; vide tant que la période est ouverte. |
| `date_start` | date | oui | Membre depuis |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | Motif de fin |
| `is_current` | boolean |  | Actuel: Valable aujourd'hui. *(calculé)* |
| `party_id` | → `atrion.party` | oui | Partie |
| `role_id` | → `atrion.master.membership.role` | oui | Rôle |
| `role_label` | char |  | Rôle du membre: Le rôle selon le genre du membre : propriétaire, sinon neutre. *(calculé)* |
| `share` | float |  | Part: Fraction comprise entre 0 et 1, par exemple une quote-part de copropriété. |


## Contacts

Les contacts sont les `res.partner` d'Odoo. atrion ajoute des champs avec le préfixe `atrion_` et gère les moyens de communication dans un modèle propre.

### res.partner

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_communication_ids` | ⇇ `atrion.communication` |  | Communication |
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
| `atrion_is_party_address` | boolean |  | Adresse d'une communauté: Le contact d'adresse d'une communauté; il n'est jamais membre lui-même. |
| `atrion_managed` | boolean |  | Contact atrion: Défini par atrion dès qu'atrion utilise ce contact. Les vues atrion, REST et MCP n'affichent que ceux-ci. |
| `atrion_membership_ids` | ⇇ `atrion.party.membership` |  | Affiliations à des parties |
| `atrion_merged_ids` | ⇇ `atrion.merged.contact` |  | Contacts fusionnés: Doublons fusionnés dans ce contact, avec les clés d'import par lesquelles un import ultérieur le reconnaît. |
| `atrion_name_key` | char |  | Nom pour la recherche de doublons |
| `atrion_notification_channel_id` | → `atrion.master.notification.channel` |  | Canal de notification: Comment les lettres et les communications parviennent au contact. |
| `atrion_party_id` | → `atrion.party` |  | Partie de cette adresse *(calculé)* |
| `atrion_search_key` | char |  | Terme de recherche: Nom court pour trouver rapidement le contact. |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `company_type` | selection |  | Type de société: Bascule entre personne et entreprise ; identique à «Est une société». *(calculé)* |
| `industry_id` | → `res.partner.industry` |  | Branche/profession: Branche d'une entreprise ou profession d'une personne ; gérée dans les données de base. |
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

atrion: communication. Module `atrion`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `communication_type_code` | char |  | Code du type: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. *(calculé)* |
| `communication_type_id` | → `atrion.master.communication.type` | oui | Type |
| `is_default` | boolean |  | Par défaut: Adresse par défaut de ce type; le téléphone et l'e-mail sont enregistrés sur le contact. |
| `note` | char |  | Remarque: Par exemple: seulement le soir. |
| `partner_id` | → `res.partner` | oui | Contact |
| `sequence` | integer |  | Séquence |
| `value` | char | oui | Valeur |


### res.partner.bank

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_date_end` | date |  | Valable jusqu'au |
| `atrion_date_start` | date |  | Valable dès |
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
| `atrion_holder_address` | char |  | Adresse du titulaire du compte: Adresse d'un titulaire de compte différent. |
| `atrion_note` | char |  | Remarque |
| `atrion_usage_id` | → `atrion.master.bank.usage` |  | Utilisation |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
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
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
| `atrion_is_management_company` | boolean |  | Société de gérance: La gérance elle-même, par opposition aux sociétés de ses mandats. |
| `atrion_mandate_id` | → `atrion.mandate` |  | Mandat: Défini pour la société d'un mandat. |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |


### atrion.management.unit

atrion: gérance. Module `atrion`, hérite de `atrion.master.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
| `code` | char | oui | Code: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. |
| `locked` | boolean |  | Verrouillé: Livré avec atrion et en lecture seule : atrion s'appuie sur ses codes. *(calculé)* |
| `management_company_id` | → `res.company` | oui | Société de gérance |
| `name` | char | oui | Nom |
| `name_translations` | html |  | Traductions: Le nom dans chaque langue active. *(calculé)* |
| `partner_id` | → `res.partner` |  | Adresse: Adresse et expéditeur des lettres de cette gérance. |
| `sequence` | integer |  | Séquence |
| `team_ids` | ⇄ `atrion.team` |  | Équipes: Les équipes qui travaillent pour cette gérance. |
| `user_ids` | ⇄ `res.users` |  | Utilisateurs: Les atrion User qui voient les mandats de cette gérance. |


### atrion.team

atrion : équipe. Module `atrion`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `clerk_user_id` | → `res.users` |  | Gestionnaire |
| `code` | char |  | Code: Clé courte fixe de l'équipe, p. ex. son numéro dans Rimo (``verwgebiet``). |
| `email` | char |  | E-mail |
| `management_unit_ids` | ⇄ `atrion.management.unit` |  | Gérances: Les gérances pour lesquelles l'équipe travaille. |
| `mandate_count` | integer |  | Nombre de mandats *(calculé)* |
| `mandate_ids` | ⇇ `atrion.mandate` |  | Mandats |
| `member_ids` | ⇄ `res.users` |  | Membres |
| `name` | char | oui | Nom |
| `phone` | char |  | Téléphone |
| `responsible_user_id` | → `res.users` |  | Responsable |
| `sequence` | integer |  | Séquence |


### res.users

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
| `atrion_management_unit_ids` | ⇄ `atrion.management.unit` |  | Gérances: Un atrion User ne voit que les mandats de ces gérances. |
| `atrion_team_ids` | ⇄ `atrion.team` |  | Équipes: Les équipes dont l'utilisateur est membre. |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |


## Import

Un import regroupe toutes les écritures d'une reprise depuis un ancien système et peut être annulé.

### atrion.import.run

atrion: exécution d'import. Module `atrion`, hérite de `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `created_count` | integer |  | Créés: Enregistrements créés, tous types confondus (rapport : created). |
| `date_end` | datetime |  | Terminé |
| `date_start` | datetime | oui | Démarré |
| `dry_run_names` | json |  | Contacts de l'essai: Clés de nom qu'un essai aurait créées, afin qu'il refuse les mêmes doublons que l'importation. Vidées à la fin de l'exécution. |
| `kind` | selection | oui | Type |
| `operator` | char |  | Exécuté par: La personne qui a lancé l'importation dans l'importateur ; l'utilisateur est son utilisateur technique. |
| `refused_count` | integer |  | Refusés: Enregistrements refusés par atrion, tous types confondus (rapport : refused). |
| `report` | json |  | Rapport: Quantités par type de données; aucune valeur d'enregistrement. |
| `source` | selection | oui | Source d'import |
| `state` | selection | oui | Statut |
| `user_id` | → `res.users` | oui | Démarré par |


## Données de base

Toutes les listes de sélection ont les mêmes champs issus de `atrion.master.mixin`. Les listes verrouillées (`atrion.master.locked.mixin`) sont livrées avec atrion et ne peuvent pas être modifiées ; les programmes renvoient à leurs valeurs par `code`.

| Modèle | Description | Modifiable |
|---|---|---|
| `atrion.master.bank.usage` | atrion : utilisation du compte bancaire | non, verrouillée |
| `atrion.master.communication.type` | atrion : type de communication | non, verrouillée |
| `atrion.master.community.type` | atrion : type de communauté | non, verrouillée |
| `atrion.master.floor` | atrion : étage | non, verrouillée |
| `atrion.master.management.scope` | atrion : type de gérance | non, verrouillée |
| `atrion.master.mandate.state` | atrion : statut de mandat | non, verrouillée |
| `atrion.master.mandate.type` | atrion : type de mandat | non, verrouillée |
| `atrion.master.membership.end.reason` | atrion : motif de fin d'affiliation | non, verrouillée |
| `atrion.master.membership.role` | atrion : rôle dans la partie | non, verrouillée |
| `atrion.master.notification.channel` | atrion : canal de notification | non, verrouillée |
| `atrion.master.party.type` | atrion : type de partie | non, verrouillée |
| `atrion.master.property.type` | atrion : type d'immeuble | non, verrouillée |
| `atrion.master.termination.reason` | atrion : motif de résiliation | non, verrouillée |
| `atrion.master.unit.type` | atrion : type d'objet | non, verrouillée |
| `atrion.master.unit.usage` | atrion : utilisation | non, verrouillée |
| `atrion.master.vacancy.reason` | atrion : motif de vacance | non, verrouillée |

Champs communs :

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
| `code` | char | oui | Code: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. |
| `locked` | boolean |  | Verrouillé: Livré avec atrion et en lecture seule : atrion s'appuie sur ses codes. *(calculé)* |
| `name` | char | oui | Nom |
| `name_translations` | html |  | Traductions: Le nom dans chaque langue active. *(calculé)* |
| `sequence` | integer |  | Séquence |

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

atrion : client API. Module `atrion_api`, hérite de `atrion.history.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `access` | selection | oui | Accès: Lecture seule : uniquement les opérations qui ne modifient rien, avec des clés en lecture seule. |
| `active` | boolean |  | Actif |
| `all_mandates` | boolean |  | Tous les mandats: Tous les mandats, y compris ceux créés ultérieurement (reprise et exploitation). |
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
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

atrion : client OAuth. Module `atrion_api`, hérite de `atrion.history.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif: Inactif : aucun nouveau jeton. |
| `api_client_id` | → `atrion.api.client` |  | Client API |
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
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

atrion : modèle de client OAuth. Module `atrion_api`, hérite de `atrion.history.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
| `confidential` | boolean |  | Avec secret |
| `name` | char | oui | Nom |
| `note` | text |  | Remarque |
| `redirect_uris` | text | oui | URI de redirection: Une adresse par ligne. |
| `scopes` | selection | oui | Portées |
| `sequence` | integer |  | Séquence |


### atrion.oauth.grant

atrion : application connectée. Module `atrion_api`, hérite de `atrion.history.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `apikey_id` | integer |  | Jeton d'accès |
| `atrion_history_html` | html |  | Historique: Les modifications de cet enregistrement telles que l'audit les a enregistrées ; elles apparaissent environ une minute plus tard. *(calculé)* |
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
