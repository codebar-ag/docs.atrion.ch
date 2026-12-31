---
description: "Le modèle de données d'atrion : mandats, parc, baux, parties, données de base et interface avec tous les champs, généré du code."
---

<!-- Erzeugt von scripts/gen_datenmodell.py aus docs/entwickler/datenmodell.json, bitte nicht von Hand ändern. -->

# Modèle de données

Les modèles qu'atrion ajoute à Odoo, avec tous leurs champs propres. Les champs d'Odoo lui-même ne figurent pas ici. La façon dont atrion s'appuie sur Odoo est décrite sous [atrion et Odoo](aufbau.md).

## Vue d'ensemble

Les références les plus importantes (`many2one`). Mandat est `atrion.mandate`, partie `atrion.party`, affiliation `atrion.party.membership`, contact `res.partner`, entreprise `res.company`, gérance `atrion.management.unit`. Le titulaire d'un mandat est toujours une partie.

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
    Immeuble }o--|| Mandat : "mandat"
    Batiment }o--|| Immeuble : "immeuble"
    Objet }o--|| Immeuble : "immeuble"
    Objet }o--o| Batiment : "bâtiment"
    Bail }o--|| Objet : "objet"
    Bail }o--o| Bail : "bail principal"
    PartieLocataire }o--|| Bail : "bail"
    PartieLocataire }o--|| Partie : "partie"
    Loyer }o--|| Bail : "bail"
    Garantie }o--|| Bail : "bail"
    Resiliation }o--|| Bail : "bail"
    DemandeProtection }o--|| Contact : "personne"
```

**Clés d'import.** Chaque modèle métier hérite de `atrion.import.mixin` avec `import_source`, `import_internal_key` et `import_reference`. Pour `res.partner` et `res.partner.bank`, ils s'appellent `atrion_import_…`. Les tableaux ci-dessous les omettent.

## Mandats

Un mandat est un immeuble géré. Chaque mandat a sa propre entreprise Odoo (`res.company`) pour la comptabilité.

### atrion.mandate

atrion : mandat. Module `atrion_accounting, atrion_api, atrion_base, atrion_contracts, atrion_documents, atrion_mandates, atrion_properties, atrion_quality, atrion_receivables`, hérite de `atrion.chosen.mandates.mixin`, `atrion.contract.rent.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `atrion.team.link.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `atrion_document_count` | integer |  | Nombre de documents *(calculé)* |
| `atrion_documents_folder_id` | → `documents.document` |  | Dossier des documents |
| `atrion_map_sight` | selection |  | Droit *(calculé)* |
| `atrion_map_user_id` | → `res.users` |  | Utilisateur *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `bank_account_ids` | ⇄ `res.partner.bank` |  | Comptes bancaires: Les comptes de la société du mandat valables aujourd'hui. *(calculé)* |
| `building_count` | integer |  | Nombre de bâtiments *(calculé)* |
| `company_id` | → `res.company` | oui | Entreprise |
| `contract_rent` | monetary |  | Loyer contractuel par mois: Loyer brut par mois des baux en cours aujourd'hui. *(calculé)* |
| `contract_rent_currency_id` | → `res.currency` |  | Monnaie du loyer contractuel *(calculé)* |
| `date_end` | date |  | Fin de la gestion |
| `date_start` | date | oui | Début de la gestion |
| `fiscal_year_end_month` | selection |  | L’exercice se termine en: Mois dont le dernier jour clôt l’exercice du mandat ; décembre, sauf convention contraire. *(calculé)* |
| `lang` | selection | oui | Langue |
| `lease_count` | integer |  | Nombre de baux *(calculé)* |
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
| `property_ids` | ⇇ `atrion.property` |  | Immeubles |
| `retention_years` | integer | oui | Conservation (années): Au moins 10 ans (CO art. 958f). |
| `state` | selection | oui | Statut |
| `team_ids` | ⇄ `atrion.team` |  | Équipes: Les équipes qui s'occupent de ce mandat, en plus de celles de sa gérance. |
| `termination_date` | date |  | Résilié le |
| `termination_reason_id` | → `atrion.master.termination.reason` |  | Motif de résiliation |
| `unit_count` | integer |  | Nombre d'objets *(calculé)* |
| `vacancy_count` | integer |  | Objets vacants: Objets vacants aujourd'hui pour un motif compté dans le taux de vacance. *(calculé)* |
| `vat_liable` | boolean |  | Assujetti à la TVA: La comptabilité du mandat est inscrite au registre TVA, avec le numéro TVA de la société du mandat. |
| `vat_liable_start` | date |  | Assujetti à la TVA dès le |
| `vat_option` | boolean |  | Option TVA: Valeur par défaut pour les nouveaux immeubles du mandat : option TVA dès le début de leur gestion. L'option elle-même est tenue par immeuble (#129). |
| `vat_period` | selection | oui | Période de décompte TVA: À quelle fréquence un mandat assujetti remet son décompte TVA. |


## Parties et affiliations

Une partie est une personne, une entreprise ou une communauté (par exemple une communauté héréditaire). Ses membres sont des contacts avec rôle, part et période.

### atrion.party

atrion : partie. Module `atrion_contracts, atrion_documents, atrion_mandates, atrion_parties, atrion_properties`, hérite de `atrion.archive.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_document_count` | integer |  | Nombre de documents *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `community_default_role_id` | → `atrion.master.membership.role` |  | Rôle par défaut des membres: Rôle qu'un nouveau membre reçoit si aucun autre n'est indiqué. *(calculé)* |
| `community_name_rule` | selection |  | Règle de nom: Comment atrion forme le nom d'une communauté de ce type à partir de ses membres actuels. *(calculé)* |
| `community_type_id` | → `atrion.master.community.type` |  | Type de communauté |
| `contact_count` | integer |  | Nombre de contacts: Le contact d'adresse et les membres d'aujourd'hui. *(calculé)* |
| `decedent_id` | → `res.partner` |  | Personne décédée: Pour une hoirie : la personne décédée dont elle gère la succession. La communauté porte son nom. |
| `has_shares` | boolean |  | Les membres ont des parts: Seule une communauté dont le type connaît des parts en a ; une personne, une entreprise et un type sans parts n'affichent pas de colonne Part. *(calculé)* |
| `lease_count` | integer |  | Nombre de baux *(calculé)* |
| `mandate_count` | integer |  | Nombre de mandats: Mandats dont la partie est le propriétaire légal. *(calculé)* |
| `member_ids` | ⇄ `res.partner` |  | Membres actuels *(calculé)* |
| `members_source` | char |  | Les membres découlent de: D'où viennent les membres lorsqu'ils ne sont pas tenus à la main. *(calculé)* |
| `membership_ids` | ⇇ `atrion.party.membership` |  | Affiliations |
| `name_manual` | boolean |  | Nom saisi à la main: La communauté a son propre nom, qui reste lorsque ses membres ou ses adresses changent. Sans nom propre, il est formé à partir de ceux-ci. |
| `number` | char |  | Numéro: Attribué à partir de la séquence atrion.party.number lors de la création de la partie. |
| `ownership_ids` | ⇇ `atrion.property.ownership` |  | Propriété |
| `partner_id` | → `res.partner` | oui | Adresse: Les lettres et les factures sont envoyées à ce contact. Pour une personne ou une entreprise, il s'agit du contact lui-même. |
| `party_letter_salutation` | char |  | Formule d'appel de la partie *(calculé)* |
| `party_salutation` | char |  | Civilité de la partie *(calculé)* |
| `party_type_code` | char |  | Code du type: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. *(calculé)* |
| `party_type_id` | → `atrion.master.party.type` | oui | Type |
| `property_count` | integer |  | Nombre d'immeubles: Immeubles que la partie possède aujourd'hui. *(calculé)* |
| `share_bar` | html |  | Parts des membres *(calculé)* |
| `unit_ownership_ids` | ⇇ `atrion.unit.ownership` |  | Objets possédés |


### atrion.party.membership

atrion : affiliation. Module `atrion_parties`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.share.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `contact_id` | → `res.partner` | oui | Membre |
| `correction_note` | text |  | Note de correction |
| `date_end` | date |  | Membre jusqu'au: Dernier jour de validité ; vide tant que la période est ouverte. |
| `date_start` | date |  | Membre depuis: Vide si personne ne sait depuis quand. |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | Motif de fin |
| `is_current` | boolean |  | Actuel: Valable aujourd'hui. *(calculé)* |
| `is_single` | boolean |  | Membre unique: La partie est une personne ou une entreprise : elle n'a qu'un membre à la fois. |
| `party_has_shares` | boolean |  | La partie a des parts: Seule une communauté dont le type connaît des parts en a ; une personne, une entreprise et un type sans parts n'affichent pas de colonne Part. *(calculé)* |
| `party_id` | → `atrion.party` | oui | Partie |
| `role_id` | → `atrion.master.membership.role` | oui | Rôle |
| `role_label` | char |  | Rôle du membre: Le rôle selon le genre du membre : propriétaire, sinon neutre. *(calculé)* |
| `share` | char |  | Part: Une fraction comme au registre foncier, par exemple 1/3 ou 50/1000 ; 1/1 est le tout. |
| `share_percent` | float |  | Part (%): La part en pour cent, arrondie. Calculée à partir de la fraction. |


## Contacts

Les contacts sont les `res.partner` d'Odoo. atrion ajoute des champs avec le préfixe `atrion_` et gère les moyens de communication dans un modèle propre.

### res.partner

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_address_company_id` | → `res.partner` |  | Entreprise de l'adresse affichée *(calculé)* |
| `atrion_anonymised_on` | datetime |  | Anonymisé le: Les données personnelles de ce contact ont été effacées définitivement. |
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `atrion_communication_ids` | ⇇ `atrion.communication` |  | Autres moyens de communication: Numéros de téléphone, adresses e-mail et sites web en plus des valeurs principales du contact. |
| `atrion_contact_person_ids` | ⇇ `res.partner` |  | Personnes de contact: Personnes qui travaillent pour cette entreprise (#248). |
| `atrion_dispute_note` | text |  | Données contestées: Ce que la personne conteste et que personne ne peut vérifier, ou ce qui doit être conservé ; le texte accompagne les données partout où elles sont affichées (mention du caractère litigieux, art. 32 al. 3 LPD). |
| `atrion_duplicate_hint` | char |  | Doublons possibles: Contacts du même nom déjà connus d'atrion, affichés pendant la saisie d'un nouveau contact. *(calculé)* |
| `atrion_has_mandate` | boolean |  | Appartient à un mandat: Titulaire juridique d'un mandat, propriétaire d'un de ses immeubles ou objets, locataire ou garant d'un bail, ou membre d'une telle partie. *(calculé)* |
| `atrion_is_party_address` | boolean |  | Adresse d'une communauté: Le contact d'adresse d'une communauté ; il n'est jamais membre lui-même. |
| `atrion_lease_count` | integer |  | Baux du contact: Baux des parties dont le contact est ou était membre. *(calculé)* |
| `atrion_managed` | boolean |  | Contact atrion: Défini par atrion dès qu'atrion utilise ce contact. Les vues atrion, REST et MCP n'affichent que ceux-ci. |
| `atrion_membership_ids` | ⇇ `atrion.party.membership` |  | Affiliations à des parties |
| `atrion_merged_ids` | ⇇ `atrion.merged.contact` |  | Contacts fusionnés: Doublons fusionnés dans ce contact, avec leurs clés d'import. |
| `atrion_name_key` | char |  | Nom pour la recherche de doublons |
| `atrion_notification_channel_id` | → `atrion.master.notification.channel` |  | Canal de notification: Comment les lettres et les communications parviennent au contact. |
| `atrion_party_count` | integer |  | Nombre de parties: Parties dont le contact est membre aujourd'hui ou dont il est l'adresse. *(calculé)* |
| `atrion_party_id` | → `atrion.party` |  | Partie de cette adresse *(calculé)* |
| `atrion_phone_formatted` | char |  | Téléphone pour la lecture *(calculé)* |
| `atrion_property_count` | integer |  | Nombre d'immeubles de ses parties: Immeubles que ses parties possèdent aujourd'hui. *(calculé)* |
| `atrion_relation_badge` | char |  | Badge de la relation: P. ex. «sous curatelle» tant qu'une curatelle est en cours. *(calculé)* |
| `atrion_relation_ids` | ⇄ `atrion.contact.relation` |  | Relations: Relations du contact dans les deux sens, en cours et terminées. *(calculé)* |
| `atrion_search_key` | char |  | Terme de recherche: Nom court pour trouver rapidement le contact. |
| `atrion_self_id` | → `res.partner` |  | Nom: Le contact lui-même, pour qu'une liste affiche son nom comme lien. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_type` | selection |  | Type de société: Bascule entre personne et entreprise ; identique à «Est une société». *(calculé)* |
| `industry_id` | → `res.partner.industry` |  | Branche/profession: Branche d'une entreprise ou profession d'une personne ; gérée dans les données de base. |
| `is_company` | boolean |  | Est une société: Cochez si ce contact est une société, sinon il s'agit d'un particulier |
| `l10n_ch_academic_title` | char |  | Titre académique: Par exemple Dr ou Prof. |
| `l10n_ch_address_block` | text |  | Bloc d'adresse: Bloc destinataire selon les règles de La Poste Suisse. |
| `l10n_ch_address_block_manual` | boolean |  | Bloc d'adresse saisi manuellement: Conserver le bloc d'adresse tel que saisi ; il n'est plus généré. |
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
| `l10n_ch_zefix_pending` | boolean |  | En attente de ZEFIX |
| `l10n_ch_zefix_status` | selection |  | Statut au registre du commerce |
| `l10n_ch_zefix_updated_at` | datetime |  | Mis à jour depuis ZEFIX |
| `type` | selection |  | Type d'adresse |


### atrion.communication

atrion : communication. Module `atrion_parties, atrion_privacy`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `communication_type_code` | char |  | Code du type: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. *(calculé)* |
| `communication_type_id` | → `atrion.master.communication.type` | oui | Type |
| `note` | char |  | Remarque: Par exemple : seulement le soir. |
| `partner_id` | → `res.partner` | oui | Contact |
| `sequence` | integer |  | Séquence |
| `value` | char | oui | Valeur |


### res.partner.bank

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_date_end` | date |  | Valable jusqu'au |
| `atrion_date_start` | date |  | Valable dès |
| `atrion_holder_address` | char |  | Adresse du titulaire du compte: Adresse d'un titulaire de compte différent. |
| `atrion_note` | char |  | Remarque |
| `atrion_own_mandate_ids` | ⇄ `atrion.mandate` |  | Mandats: Les mandats dont la société détient ce compte. *(calculé)* |
| `atrion_usage_id` | → `atrion.master.bank.usage` |  | Utilisation |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `l10n_ch_bank_id` | → `l10n_ch.bank` |  | Banque (répertoire): La banque de l'IID dans le répertoire des banques de SIX, déduite de l'IBAN. |
| `l10n_ch_bank_notice` | selection |  | Avis sur la banque |
| `l10n_ch_bank_notice_text` | char |  | Texte de l'avis sur la banque *(calculé)* |
| `l10n_ch_country_entered` | boolean |  | Pays saisi: Quelqu'un a choisi un autre pays que celui de la banque ou du titulaire : il reste. |
| `l10n_ch_iid` | integer |  | IID: Positions 5 à 9 d'un IBAN suisse ou liechtensteinois. |


## Organisation

La société de gérance est l'unique `res.company` avec `atrion_is_management_company`. Les gérances la divisent en unités. Les équipes (app Autorisations) s'occupent des mandats.

### res.company

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `account_return_periodicity` | selection | oui | Délai en unité: Périodicité |
| `atrion_is_management_company` | boolean |  | Société de gérance: La gérance elle-même, par opposition aux sociétés de ses mandats. |
| `atrion_mandate_id` | → `atrion.mandate` |  | Mandat: Défini pour la société d'un mandat. |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `extract_bank_statement_digitalization_mode` | selection |  | Mode de numérisation des relevés bancaires |
| `extract_in_invoice_digitalization_mode` | selection |  | Mode de numérisation des factures fournisseurs |


### atrion.management.unit

atrion : gérance. Module `atrion_base, atrion_documents, atrion_properties`, hérite de `atrion.master.mixin`, `atrion.team.link.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `code` | char | oui | Code: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. |
| `letterhead_color` | char | oui | Couleur: Couleur du nom et des titres, p. ex. #0B1F3A. |
| `letterhead_font` | selection | oui | Police |
| `letterhead_footer` | text |  | Pied de page: En bas de chaque page ; sans indication, la ligne d'expéditeur. |
| `letterhead_line_color` | char | oui | Couleur des lignes: Couleur des lignes dans les tableaux et au-dessus du pied de page, p. ex. #C3CFDB. |
| `letterhead_logo` | binary |  | Logo: Affiché en haut des documents à la place du nom. |
| `letterhead_logo_base64` | text |  | Logo (base64): Le fichier image (PNG, JPEG ou SVG), encodé en base64 ; null supprime le logo. *(calculé)* |
| `letterhead_place` | char |  | Lieu: Devant la date ; sans indication, la localité de la gérance. |
| `letterhead_sender` | text |  | Expéditeur: Les lignes en haut à droite des documents ; sans indication, l'adresse de la gérance. |
| `letterhead_sender_line` | char |  | Ligne d'expéditeur: Une ligne au-dessus du destinataire dans la fenêtre d'adresse ; sans indication, nom et adresse de la gérance. |
| `letterhead_window` | selection | oui | Fenêtre d'adresse: Côté de la fenêtre des enveloppes ; la SN 010130 admet les deux. |
| `locked` | boolean |  | Verrouillé: Livré avec atrion et en lecture seule : atrion s'appuie sur ses codes. *(calculé)* |
| `management_company_id` | → `res.company` | oui | Société de gérance |
| `mandate_count` | integer |  | Nombre de mandats *(calculé)* |
| `name` | char | oui | Nom |
| `name_translations` | html |  | Traductions: Le nom dans chaque langue active. *(calculé)* |
| `partner_id` | → `res.partner` |  | Adresse: Adresse et expéditeur des lettres de cette gérance. |
| `property_count` | integer |  | Nombre d'immeubles *(calculé)* |
| `sequence` | integer |  | Séquence |
| `team_ids` | ⇄ `atrion.team` |  | Équipes: Les équipes qui travaillent pour cette gérance ; leurs membres voient ses mandats. |
| `unit_count` | integer |  | Nombre d'objets *(calculé)* |


### atrion.team

atrion : équipe. Module `atrion_base`, hérite de `atrion.archive.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.team.link.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `clerk_user_ids` | ⇄ `res.users` |  | Gestionnaire: Les membres dont le rôle fait le travail quotidien. |
| `code` | char |  | Code: Clé courte fixe de l'équipe, p. ex. son numéro dans Rimo (``verwgebiet``). |
| `email` | char |  | E-mail |
| `management_unit_ids` | ⇄ `atrion.management.unit` |  | Gérances: L'équipe travaille pour tous les mandats de ces gérances. |
| `mandate_count` | integer |  | Nombre de mandats: Les mandats auxquels l'équipe est attribuée, directement ou par une gérance. *(calculé)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandats: Les mandats auxquels l'équipe est attribuée directement. |
| `member_ids` | ⇇ `atrion.team.member` |  | Membres |
| `name` | char | oui | Nom |
| `phone` | char |  | Téléphone |
| `responsible_user_ids` | ⇄ `res.users` |  | Responsable: Les membres dont le rôle répond des mandats de l'équipe. |
| `sequence` | integer |  | Séquence |
| `user_ids` | ⇄ `res.users` |  | Personnes |


### res.users

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_management_unit_ids` | ⇄ `atrion.management.unit` |  | Gérances: Les gérances auxquelles les équipes de la personne sont attribuées : un atrion User voit leurs mandats. *(calculé)* |
| `atrion_team_ids` | ⇄ `atrion.team` |  | Équipes: Les équipes dont l'utilisateur est membre. |
| `atrion_team_member_ids` | ⇇ `atrion.team.member` |  | Équipes et rôles |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |


## Parc immobilier

Un immeuble appartient à un mandat, comprend des bâtiments et se compose d'objets. La propriété, le loyer théorique et les clés de répartition sont des tranches de temps avec un début et une fin.

### atrion.property

atrion : immeuble. Module `atrion_contracts, atrion_documents, atrion_properties, atrion_quality, atrion_receivables`, hérite de `atrion.chosen.mandates.mixin`, `atrion.contract.rent.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `atrion.vat.option.mixin`, `l10n_ch.address.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `allocation_keys_html` | html |  | Clés de répartition *(calculé)* |
| `analytic_account_id` | → `account.analytic.account` |  | Compte analytique: Créé avec l'immeuble dans le plan « Immeubles » de la société du mandat ; code et nom suivent l'immeuble. |
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `atrion_document_count` | integer |  | Nombre de documents *(calculé)* |
| `atrion_documents_folder_id` | → `documents.document` |  | Dossier des documents |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `before_end` | json |  | Avant la fin: Ce qui s'est terminé avec l'immeuble, pour le rétablir quand la fin est annulée. |
| `building_count` | integer |  | Nombre de bâtiments *(calculé)* |
| `building_ids` | ⇇ `atrion.building` |  | Bâtiments |
| `canton_id` | → `res.country.state` |  | Canton |
| `city` | char | oui | Localité |
| `city_id` | → `res.city` |  | Localité officielle: La localité officielle du NPA. |
| `company_id` | → `res.company` |  | Entreprise |
| `condominium_house_html` | html |  | Vue de l'immeuble *(calculé)* |
| `condominium_unit_ids` | ⇇ `atrion.unit` |  | Lots PPE: Les objets actifs, de l’étage le plus haut vers le bas. *(calculé)* |
| `contract_rent` | monetary |  | Loyer contractuel par mois: Loyer brut par mois des baux en cours aujourd'hui. *(calculé)* |
| `contract_rent_currency_id` | → `res.currency` |  | Monnaie du loyer contractuel *(calculé)* |
| `country_id` | → `res.country` | oui | Pays |
| `currency_id` | → `res.currency` |  | Devise *(calculé)* |
| `date_end` | date |  | Fin de la gestion |
| `date_start` | date | oui | Début de la gestion |
| `egrid` | char |  | EGRID: Identificateur fédéral de l'immeuble au registre foncier : CH et 12 chiffres. |
| `end_reason` | text |  | Motif de fin: Pourquoi la gestion de l'immeuble se termine. |
| `is_condominium` | boolean |  | PPE (propriété par étages): Le mandat est de type PPE : les objets ont leurs propres propriétaires. *(calculé)* |
| `l10n_ch_bfs_number` | integer |  | Numéro OFS *(calculé)* |
| `l10n_ch_house_number_suffix` | char |  | Complément du numéro de maison: Par exemple a dans 12a. |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Commune: Commune de l'adresse, d'après le répertoire officiel des localités. |
| `lease_count` | integer |  | Nombre de baux *(calculé)* |
| `lease_notice_dates` | char |  | Termes de résiliation usuels: Jours de l’année pour lesquels on résilie en ce lieu, p. ex. 31.3., 30.9. ; proposés pour les nouveaux baux à la place des termes du type de bail. |
| `mandate_id` | → `atrion.mandate` | oui | Mandat |
| `mandate_number` | char |  | Numéro du mandat *(calculé)* |
| `market_value` | monetary |  | Valeur vénale |
| `mortgage_ids` | ⇇ `atrion.property.mortgage` |  | Hypothèques |
| `mortgage_total` | monetary |  | Hypothèques aujourd’hui: Somme des hypothèques en cours aujourd’hui. *(calculé)* |
| `name` | char | oui | Nom: Proposé à partir de la rue et du numéro si vide. |
| `note` | html |  | Description |
| `number` | char | oui | Numéro: Unique dans toute l'instance ; proposé par la séquence si vide. |
| `number_sort` | integer |  | Numéro (pour le tri) |
| `owner_count` | integer |  | Propriétaires aujourd'hui: Nombre de parties propriétaires de l'immeuble aujourd'hui. *(calculé)* |
| `owner_count_label` | char |  | Propriétaires aujourd'hui (texte) *(calculé)* |
| `owner_differs` | boolean |  | Propriétaires différents du titulaire: Les propriétaires d'aujourd'hui ne sont pas seulement le titulaire du mandat. Simple remarque : c'est permis, p. ex. quand un héritier a vendu une part. *(calculé)* |
| `owner_differs_hint` | html |  | Remarque sur les propriétaires *(calculé)* |
| `owner_share` | float |  | Détenu ce jour (%): Somme des parts des propriétaires actuels, en %. *(calculé)* |
| `owner_share_label` | char |  | Détenu aujourd'hui (texte) *(calculé)* |
| `ownership_bar` | html |  | Parts aujourd'hui *(calculé)* |
| `ownership_form_hint` | char |  | Remarque forme de propriété *(calculé)* |
| `ownership_form_id` | → `atrion.master.ownership.form` |  | Forme de propriété: Comme au registre foncier. Proposée d'après les parties propriétaires aujourd'hui : une partie propriété individuelle, plusieurs copropriété, une communauté héréditaire ou une société simple propriété commune, un mandat PPE propriété par étages. Modifiez-la si le registre foncier dit autre chose. |
| `ownership_form_manual` | boolean |  | Forme de propriété saisie à la main |
| `ownership_hint` | char |  | Remarque sur la propriété *(calculé)* |
| `ownership_ids` | ⇇ `atrion.property.ownership` |  | Propriété |
| `ownership_incomplete` | boolean |  | Propriété incomplète: Les propriétaires actuels détiennent moins de 100 %. *(calculé)* |
| `property_type_id` | → `atrion.master.property.type` | oui | Type d'immeuble |
| `state` | selection | oui | Statut |
| `state_id` | → `res.country.state` |  | Statut |
| `street_name` | char | oui | Rue |
| `street_number` | char |  | Numéro de maison |
| `target_rent_count` | integer |  | Objets avec loyer théorique *(calculé)* |
| `tax_value` | monetary |  | Valeur fiscale |
| `unit_count` | integer |  | Nombre d'objets *(calculé)* |
| `unit_ids` | ⇇ `atrion.unit` |  | Objets |
| `units_without_owner` | integer |  | Objets sans propriétaire *(calculé)* |
| `vacancy_count` | integer |  | Objets vacants: Objets vacants aujourd'hui pour un motif compté dans le taux de vacance. *(calculé)* |
| `value_quota_deviates` | boolean |  | Les quotes-parts ne totalisent pas 1000 ‰: Les quotes-parts des objets actifs ne totalisent pas 1000 ‰. *(calculé)* |
| `value_quota_label` | char |  | Quotes-parts *(calculé)* |
| `value_quota_total` | float |  | Somme des quotes-parts (‰) *(calculé)* |
| `vat_option` | boolean |  | Option TVA: Option pour la TVA aujourd'hui, selon la période ci-dessous. *(calculé)* |
| `vat_option_art22` | boolean |  | Option effective (art. 22 LTVA): Les loyers sont imposés par une option effective selon l'art. 22 LTVA («echt optiert» dans Rimo R5). |
| `vat_option_end` | date |  | Option TVA jusqu'au |
| `vat_option_full` | boolean |  | Option pour tout l'immeuble (100 %): L'option couvre tous les objets : la part d'impôt préalable de l'immeuble est de 100 % («optiert100» dans Rimo R5). |
| `vat_option_start` | date |  | Option TVA dès |
| `zip` | char | oui | NPA |


### atrion.building

atrion : bâtiment. Module `atrion_documents, atrion_properties, atrion_quality`, hérite de `atrion.archive.mixin`, `atrion.chosen.mandates.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `l10n_ch.address.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `atrion_document_count` | integer |  | Nombre de documents *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `city` | char | oui | Localité |
| `city_id` | → `res.city` |  | Localité officielle: La localité officielle du NPA. |
| `company_id` | → `res.company` |  | Entreprise |
| `country_id` | → `res.country` | oui | Pays |
| `currency_id` | → `res.currency` |  | Devise *(calculé)* |
| `egid` | integer |  | EGID: Identificateur fédéral de bâtiment (RegBL) : 1 à 999 999 999. |
| `floors_above` | integer |  | Étages hors sol |
| `floors_below` | integer |  | Étages en sous-sol |
| `group` | char |  | Groupe: Lotissement ou bloc auquel appartient le bâtiment, p. ex. « Überbauung Seepark ». |
| `gwr_checked_at` | datetime |  | Vérifié dans le RegBL |
| `insurance_value` | monetary |  | Valeur d'assurance |
| `insurance_value_date` | date |  | Valeur d'assurance au |
| `l10n_ch_bfs_number` | integer |  | Numéro OFS *(calculé)* |
| `l10n_ch_house_number_suffix` | char |  | Complément du numéro de maison: Par exemple a dans 12a. |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Commune: Commune de l'adresse, d'après le répertoire officiel des localités. |
| `mandate_id` | → `atrion.mandate` |  | Mandat *(calculé)* |
| `name` | char | oui | Nom: Proposé à partir de la rue et du numéro si vide. |
| `note` | text |  | Remarque: Interne ; jamais dans le bail ni dans une lettre. |
| `property_id` | → `atrion.property` | oui | Immeuble |
| `property_number` | char |  | Numéro de l'immeuble: Unique dans toute l'instance ; proposé par la séquence si vide. *(calculé)* |
| `property_state` | selection |  | Statut de l'immeuble *(calculé)* |
| `state_id` | → `res.country.state` |  | Canton |
| `street_name` | char | oui | Rue |
| `street_number` | char |  | Numéro de maison |
| `unit_count` | integer |  | Nombre d'objets *(calculé)* |
| `unit_ids` | ⇇ `atrion.unit` |  | Objets |
| `volume_m3` | float |  | Volume (m³) |
| `year_built` | integer |  | Année de construction |
| `year_renovated` | integer |  | Année de rénovation |
| `zip` | char | oui | NPA |


### atrion.unit

atrion : objet. Module `atrion_contracts, atrion_documents, atrion_properties, atrion_quality`, hérite de `atrion.archive.mixin`, `atrion.chosen.mandates.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `admin_number` | char |  | Numéro administratif de logement |
| `allocation_keys_html` | html |  | Clés de répartition *(calculé)* |
| `ancillary_room_ids` | ⇇ `atrion.unit.ancillary.room` |  | Locaux annexes: Locaux que les locataires utilisent seuls, p. ex. la cave K 05. |
| `area_m2` | float |  | Surface (m²): Surface louable. |
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `atrion_document_count` | integer |  | Nombre de documents *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `building_id` | → `atrion.building` |  | Bâtiment: Obligatoire sauf pour les objets extérieurs, p. ex. une place de parc extérieure. |
| `building_name` | char |  | Nom du bâtiment: Proposé à partir de la rue et du numéro si vide. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `currency_id` | → `res.currency` |  | Devise *(calculé)* |
| `end_reason` | char |  | Motif de fin: Pourquoi l'objet a pris fin, indiqué lors de l'archivage. |
| `equipment_ids` | ⇄ `atrion.master.equipment` |  | Équipement: Ce que l'objet possède, p. ex. lave-vaisselle, balcon, parquet. |
| `ewid` | integer |  | EWID: Identificateur fédéral de logement (RegBL) dans l'EGID du bâtiment : 1 à 999. |
| `external_number_ids` | ⇇ `atrion.unit.external.number` |  | Numéros externes |
| `first_target_charges` | monetary |  | Acompte frais accessoires: Acompte de chauffage et de frais accessoires par mois. *(calculé)* |
| `first_target_needed` | boolean |  | Premier loyer théorique requis *(calculé)* |
| `first_target_net` | monetary |  | Loyer net théorique: Loyer net par mois auquel l'objet doit être loué. *(calculé)* |
| `first_target_rent` | json |  | Premier loyer théorique *(calculé)* |
| `first_target_start` | date |  | Loyer théorique dès le *(calculé)* |
| `first_vacancy_start` | date |  | Début de la première vacance: Conservé lorsqu'une autre occupation remplace la première vacance, afin de la rétablir si celle-ci est déplacée. |
| `fit_out_standard_id` | → `atrion.master.fit.out.standard` |  | Standard d'aménagement: Comment l'objet est aménagé, p. ex. supérieur. |
| `floor_id` | → `atrion.master.floor` |  | Étage |
| `full_number` | char |  | Numéro complet: Numéro d'immeuble et d'objet, p. ex. 12/101. |
| `is_condominium` | boolean |  | PPE (propriété par étages): Le mandat est de type PPE : les objets ont leurs propres propriétaires. *(calculé)* |
| `key_override_ids` | ⇇ `atrion.unit.key.override` |  | Dérogations aux clés |
| `lease_charges` | monetary |  | Frais accessoires du bail: Frais accessoires par mois, en acompte et au forfait. *(calculé)* |
| `lease_count` | integer |  | Nombre de baux *(calculé)* |
| `lease_date_end` | date |  | Loué jusqu'au *(calculé)* |
| `lease_date_start` | date |  | Loué depuis *(calculé)* |
| `lease_gross` | monetary |  | Loyer brut du bail: Loyer net et frais accessoires par mois. *(calculé)* |
| `lease_id` | → `atrion.lease` |  | Bail aujourd'hui *(calculé)* |
| `lease_ids` | ⇇ `atrion.lease` |  | Baux |
| `lease_name` | char |  | Désignation dans le bail: Par défaut : le nom. |
| `lease_net` | monetary |  | Loyer net du bail: Loyer net par mois, rabais déduits. *(calculé)* |
| `lease_note` | text |  | Note pour le bail |
| `lease_rent_difference` | monetary |  | Écart avec le loyer théorique: Loyer net moins loyer net théorique ; vide si l'un des deux manque. *(calculé)* |
| `lease_rent_id` | → `atrion.lease.rent` |  | Loyer actuel du bail *(calculé)* |
| `lease_sequence` | integer |  | Dernier numéro de bail: Numéro courant du dernier bail de l’objet ; un numéro n’est jamais attribué deux fois. |
| `lease_tenant_id` | → `atrion.party` |  | Locataire actuel *(calculé)* |
| `mandate_id` | → `atrion.mandate` |  | Mandat *(calculé)* |
| `name` | char | oui | Nom: Proposé selon le type, les pièces, l'étage et la position, p. ex. « Appartement de 3.5 pièces, 2e étage gauche ». |
| `note` | text |  | Remarque: Interne ; jamais dans le bail ni dans une lettre. |
| `number` | char | oui | Numéro: Unique dans l'immeuble ; vide, le prochain numéro libre. |
| `number_sort` | integer |  | Numéro (pour le tri) |
| `occupancy_count` | integer |  | Nombre d'occupations *(calculé)* |
| `occupancy_id` | → `atrion.occupancy` |  | Occupation aujourd'hui *(calculé)* |
| `occupancy_ids` | ⇇ `atrion.occupancy` |  | Occupation |
| `occupancy_state` | selection |  | Statut: Déduit uniquement de l'occupation, jamais saisi à la main ; mis à jour chaque nuit. |
| `oto_id` | char |  | OTO-ID: Identifiant de la prise fibre : le numéro externe en cours du type «Fibre optique (OTO)». |
| `owner_address` | char |  | Adresse du propriétaire *(calculé)* |
| `owner_ids` | ⇇ `atrion.unit.ownership` |  | Propriétaires |
| `owner_occupied_label` | char |  | Utilisation: Si le propriétaire habite l'objet, sinon l'état actuel de l'objet. *(calculé)* |
| `owner_since` | date |  | Propriétaire depuis *(calculé)* |
| `owner_today_ids` | ⇄ `atrion.party` |  | Propriétaires aujourd'hui *(calculé)* |
| `owner_today_label` | char |  | Propriétaire: Les parties qui possèdent l'objet aujourd'hui. *(calculé)* |
| `physical_number` | char |  | Numéro physique de logement |
| `position` | char |  | Position: Gauche, milieu, droite, ... |
| `predecessor_ids` | ⇄ `atrion.unit` |  | Remplace: Objets que celui-ci remplace : réunis en lui ou divisés à partir d'eux. |
| `property_id` | → `atrion.property` | oui | Immeuble |
| `property_number` | char |  | Numéro de l'immeuble: Unique dans toute l'instance ; proposé par la séquence si vide. *(calculé)* |
| `property_state` | selection |  | Statut de l'immeuble *(calculé)* |
| `room_height` | float |  | Hauteur sous plafond (m) |
| `rooms` | float |  | Pièces |
| `shared_facility_ids` | ⇄ `atrion.master.shared.facility` |  | Usage commun: Locaux et surfaces que les locataires partagent avec d'autres, p. ex. la buanderie. |
| `successor_ids` | ⇄ `atrion.unit` |  | Objets suivants: Objets qui remplacent celui-ci lorsqu'il a été réuni à un autre ou divisé. Selon la règle de l'Office fédéral de la statistique (OFS), un logement réuni ou divisé reçoit un nouvel EWID dans le RegBL et l'ancien n'est pas réattribué ; il en va de même du numéro administratif. |
| `target_charges` | monetary |  | Frais accessoires: Frais accessoires par mois, en acompte et au forfait. *(calculé)* |
| `target_gross` | monetary |  | Loyer brut: Loyer net et frais accessoires par mois. *(calculé)* |
| `target_net` | monetary |  | Loyer net: Loyer net par mois, rabais déduits. *(calculé)* |
| `target_net_per_m2_year` | monetary |  | Net par m² et an: Loyer net annuel divisé par la surface de l'objet ; vide sans surface. *(calculé)* |
| `target_rent_html` | html |  | Loyer aujourd'hui *(calculé)* |
| `target_rent_id` | → `atrion.unit.target.rent` |  | Loyer théorique aujourd'hui *(calculé)* |
| `target_rent_ids` | ⇇ `atrion.unit.target.rent` |  | Loyers théoriques |
| `target_rent_start` | date |  | Valable dès *(calculé)* |
| `unit_ref` | char |  | Référence de l'objet: Le numéro complet ; la recherche accepte 12/101, 12-101 et 12 101. *(calculé)* |
| `unit_type_has_ewid` | boolean |  | Le type d'objet a un EWID: Un logement du Registre fédéral des bâtiments et des logements (RegBL). *(calculé)* |
| `unit_type_id` | → `atrion.master.unit.type` | oui | Type d'objet |
| `unit_type_outdoor` | boolean |  | Objet extérieur: Pas dans un bâtiment, par exemple une place de parc extérieure. *(calculé)* |
| `usage_id` | → `atrion.master.unit.usage` | oui | Utilisation |
| `vacancy_reason_id` | → `atrion.master.vacancy.reason` |  | Motif de vacance: Motif de la vacance aujourd'hui ; à la création, le motif de la première vacance (par défaut «vacant», «première location» pour une construction neuve). *(calculé)* |
| `vacant_since` | date |  | Vacant depuis *(calculé)* |
| `value_quota` | float |  | Quote-part (‰): Part de PPE, en pour mille. |


### atrion.property.ownership

atrion : propriété d'un immeuble. Module `atrion_properties`, hérite de `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.share.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `correction_note` | text |  | Note de correction |
| `date_end` | date |  | Propriétaire jusqu'au: Dernier jour de validité ; vide tant que la période est ouverte. |
| `date_start` | date | oui | Propriétaire dès |
| `default_owner` | boolean |  | Repris du mandat: Le titulaire du mandat, repris à la saisie de l'immeuble. Tant que l'immeuble est en brouillon, le premier propriétaire ajouté le remplace. |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | Motif de fin: Vente, succession, ... |
| `is_current` | boolean |  | Actuel: Valable aujourd'hui. *(calculé)* |
| `is_lessor` | boolean |  | Bailleur: Bailleur dans les baux de l'immeuble. |
| `mandate_id` | → `atrion.mandate` |  | Mandat *(calculé)* |
| `note` | char |  | Remarque |
| `party_id` | → `atrion.party` | oui | Propriétaire: Une personne, une entreprise ou une communauté. |
| `property_id` | → `atrion.property` | oui | Immeuble |
| `share` | char | oui | Part: Une fraction comme au registre foncier, par exemple 1/3 ou 50/1000 ; 1/1 est le tout. |
| `share_percent` | float |  | Part (%): La part en pour cent, arrondie. Calculée à partir de la fraction. |


### atrion.unit.ownership

atrion : propriétaire d'un objet PPE. Module `atrion_properties`, hérite de `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.share.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `correction_note` | text |  | Note de correction |
| `date_end` | date |  | Propriétaire jusqu'au: Dernier jour de validité ; vide tant que la période est ouverte. |
| `date_start` | date | oui | Propriétaire dès |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | Motif de fin: Vente, succession, ... |
| `is_current` | boolean |  | Actuel: Valable aujourd'hui. *(calculé)* |
| `note` | char |  | Remarque |
| `owner_occupied` | boolean |  | Y habite: Le propriétaire habite l'objet. |
| `party_id` | → `atrion.party` | oui | Propriétaire: Une personne, une entreprise ou une communauté, p. ex. un couple marié. |
| `property_id` | → `atrion.property` |  | Immeuble |
| `share` | char | oui | Part: Une fraction comme au registre foncier, par exemple 1/3 ou 50/1000 ; 1/1 est le tout. |
| `share_percent` | float |  | Part (%): La part en pour cent, arrondie. Calculée à partir de la fraction. |
| `unit_id` | → `atrion.unit` | oui | Objet |


### atrion.unit.target.rent

atrion : loyer théorique d'un objet. Module `atrion_properties`, hérite de `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.rent.mixin`, `atrion.time.slice.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `charges` | monetary |  | Frais accessoires: Frais accessoires par mois, en acompte et au forfait. |
| `company_id` | → `res.company` |  | Entreprise |
| `correction_note` | text |  | Note de correction |
| `currency_id` | → `res.currency` |  | Devise *(calculé)* |
| `date_end` | date |  | Valable jusqu'au: Dernier jour de validité ; vide tant que la période est ouverte. |
| `date_start` | date | oui | Valable dès |
| `gross` | monetary |  | Loyer brut: Loyer net et frais accessoires par mois. |
| `is_current` | boolean |  | Actuel: Valable aujourd'hui. *(calculé)* |
| `line_ids` | ⇇ `atrion.unit.target.rent.line` |  | Composantes |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `net` | monetary |  | Loyer net: Loyer net par mois, rabais déduits. |
| `net_per_m2_year` | monetary |  | Net par m² et an: Loyer net annuel divisé par la surface de l'objet ; vide sans surface. *(calculé)* |
| `note` | char |  | Remarque |
| `property_id` | → `atrion.property` |  | Immeuble |
| `unit_id` | → `atrion.unit` | oui | Objet |


### atrion.unit.target.rent.line

atrion : composante d'un loyer théorique. Module `atrion_properties`, hérite de `atrion.rent.line.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `amount` | monetary | oui | Montant par mois: CHF par mois, jamais négatif : un rabais est déduit par sa composante. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `component_id` | → `atrion.master.rent.component` | oui | Composante |
| `currency_id` | → `res.currency` |  | Devise *(calculé)* |
| `rent_id` | → `atrion.unit.target.rent` | oui | Loyer théorique |
| `sequence` | integer |  | Séquence |


### atrion.unit.ancillary.room

atrion : annexe d'un objet. Module `atrion_properties`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `area_m2` | float |  | Surface (m²) |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `number` | char |  | Numéro: Numéro du local, p. ex. K 05. |
| `property_id` | → `atrion.property` |  | Immeuble *(calculé)* |
| `room_type_id` | → `atrion.master.ancillary.room.type` | oui | Type |
| `room_unit_id` | → `atrion.unit` |  | Objet du local: Lorsque le local est lui-même un objet, p. ex. une cave du type annexe. |
| `sequence` | integer |  | Séquence |
| `unit_id` | → `atrion.unit` | oui | Objet |


### atrion.unit.external.number

atrion : numéro externe d'un objet. Module `atrion_properties`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `date_end` | date |  | Jusqu'au: Vide tant que le numéro est valable. |
| `date_start` | date |  | Dès: Vide si personne ne sait depuis quand. |
| `is_current` | boolean |  | Actuel: Valable aujourd'hui. *(calculé)* |
| `kind_id` | → `atrion.master.external.number.kind` | oui | Type |
| `number` | char | oui | Numéro |
| `provider_id` | → `atrion.party` |  | Fournisseur: Qui a attribué le numéro, p. ex. l'entreprise de relevé. |
| `unit_id` | → `atrion.unit` | oui | Objet |


### atrion.unit.key.override

atrion : dérogation à une clé de répartition d’un objet. Module `atrion_properties`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `date_end` | date |  | Jusqu'au: Vide tant que la dérogation s’applique ; ensuite, la valeur par défaut s’applique à nouveau. |
| `date_start` | date | oui | Dès |
| `is_current` | boolean |  | Actuel: Valable aujourd'hui. *(calculé)* |
| `key_id` | → `atrion.master.allocation.key` | oui | Clé |
| `note` | char |  | Motif: Pourquoi la valeur diffère de la valeur par défaut. |
| `unit_id` | → `atrion.unit` | oui | Objet |
| `value` | float | oui | Valeur |


### atrion.property.mortgage

atrion : hypothèque d’un immeuble. Module `atrion_properties`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `amount` | monetary | oui | Montant |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `collateral` | char |  | Gage immobilier: Cédule hypothécaire ou autre garantie au registre foncier, p. ex. cédule hypothécaire de registre CHF 2’000’000, 1er rang. |
| `company_id` | → `res.company` |  | Entreprise |
| `currency_id` | → `res.currency` |  | Devise *(calculé)* |
| `date_end` | date |  | Jusqu'au: Fin de la durée ; vide pour une hypothèque sans durée fixe. |
| `date_start` | date | oui | Dès |
| `interest_rate` | float |  | Taux d’intérêt (%): Taux annuel en pour cent, p. ex. 1.85 ; pour une hypothèque SARON, la marge. |
| `is_current` | boolean |  | Actuel: Valable aujourd'hui. *(calculé)* |
| `lender_id` | → `atrion.party` | oui | Prêteur: Qui prête l’argent, en général une banque. |
| `mortgage_type_id` | → `atrion.master.mortgage.type` | oui | Type |
| `note` | char |  | Remarque |
| `notice_months` | integer |  | Délai de résiliation (mois): Pour une hypothèque sans durée fixe, p. ex. 3 ou 6. |
| `property_id` | → `atrion.property` | oui | Immeuble |


## Baux

Un bail porte sur un seul objet ; `main_lease_id` relie par exemple une place de parc à l'appartement. Locataire, loyer, garantie de loyer, cautionnement et résiliation sont des modèles propres avec leur propre historique. `atrion.occupancy` et `atrion.rent.roll` sont des vues de la base de données : elles montrent ce qui découle des baux et des objets et ne peuvent pas être modifiées.

### atrion.lease

atrion : bail. Module `atrion_contracts, atrion_documents, atrion_lease_forms, atrion_receivables`, hérite de `atrion.chosen.mandates.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `atrion.vat.option.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `activated` | boolean |  | A été activé: Aussi après sa fin et dans les archives ; un projet archivé comme tel n'a jamais couru. |
| `active` | boolean |  | Actif |
| `agreements` | html |  | Conventions particulières |
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `atrion_document_count` | integer |  | Nombre de documents *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `correspondence_address` | text |  | Adresse pour les lettres *(calculé)* |
| `correspondence_contact_for_id` | → `atrion.party` |  | Contact pour les lettres valable pour: Le locataire pour lequel le contact a été choisi : un locataire suivant ne le reprend pas. |
| `correspondence_contact_id` | → `res.partner` |  | Contact pour les lettres |
| `correspondence_to` | selection | oui | Lettres à: L'adresse de l'immeuble vaut du début à la fin du bail. |
| `covered_by_deposit_ids` | ⇄ `atrion.lease.deposit` |  | Couvert par les garanties |
| `currency_id` | → `res.currency` |  | Devise *(calculé)* |
| `current_lessor_id` | → `atrion.party` |  | Bailleur actuel: Propriétaire de l'immeuble qui loue aujourd'hui, p. ex. après une vente. *(calculé)* |
| `date_end` | date |  | Fin du bail: Le dernier jour dès qu'il est connu : d'une résiliation, ou la fin de la gestion. |
| `date_fixed_end` | date |  | Durée déterminée jusqu’au: Vide : durée indéterminée. |
| `date_signed` | date |  | Date du bail: Quand le bail a été signé. |
| `date_start` | date | oui | Début du bail |
| `deposit_ids` | ⇇ `atrion.lease.deposit` |  | Garanties de loyer |
| `deposit_to_release` | boolean |  | Garantie à libérer *(calculé)* |
| `family_home` | boolean |  | Logement de la famille: Logement d’une famille : une résiliation exige l’accord des deux conjoints ou partenaires et est notifiée à chacun (art. 266m et 266n CO). |
| `furnished_room` | boolean |  | Chambre meublée: Une chambre meublée louée séparément : un délai de deux semaines suffit (art. 266e CO). |
| `guarantee_ids` | ⇇ `atrion.lease.guarantee` |  | Cautionnements |
| `handed_over` | boolean |  | Gestion remise: Le bail est passé à la prochaine gérance avec l'immeuble : il n'a pas été résilié. |
| `index_clause` | boolean |  | Bail indexé: Le loyer suit l'indice suisse des prix à la consommation (art. 269b CO). |
| `index_clause_below` | boolean |  | Peut descendre sous le premier loyer |
| `index_clause_flat_rates` | boolean |  | Les forfaits suivent l'indice |
| `index_clause_interval` | integer |  | Mois entre deux adaptations |
| `index_clause_max_rent` | monetary |  | Loyer net maximal: Par mois ; 0 : aucun convenu. |
| `index_clause_month` | integer |  | Adaptation au mois: 1 à 12 ; 0 : n'importe quel mois. |
| `index_clause_notice` | integer |  | Annonce à l'avance |
| `index_clause_notice_unit` | selection |  | Annonce en |
| `index_clause_share` | float |  | Renchérissement pris en compte (%): Part d'une variation de l'indice que le loyer suit ; 100 : la totalité. |
| `index_clause_threshold` | float |  | Seuil en points: L'indice doit varier d'autant avant que le loyer soit adapté. |
| `initial_form_checksum` | char |  | Somme de contrôle de la formule remplie: Indique si le bail correspond encore à la formule. |
| `initial_form_document_id` | → `documents.document` |  | Formule classée *(calculé)* |
| `initial_form_first_letting` | boolean |  | Première location: L'objet n'a jamais été loué : il n'y a pas de loyer précédent. |
| `initial_form_handed_over_id` | → `documents.document` |  | Formule remise: Une formule classée plus tard doit aussi être remise. |
| `initial_form_handed_over_on` | date |  | Remise le: Jour où les locataires ont reçu la formule officielle : au plus tard lors de la remise de l'objet. |
| `initial_form_improvements` | boolean |  | Hausse pour améliorations: Le loyer augmente en raison d'améliorations à plus-value. |
| `initial_form_increase_reason` | text |  | Motif de la hausse: Obligatoire si le loyer initial est plus élevé que le précédent, et pour une première location. Dans la langue de la formule. |
| `initial_form_late` | boolean |  | Remise trop tard *(calculé)* |
| `initial_form_previous_advance` | monetary |  | Acomptes de frais accessoires précédents |
| `initial_form_previous_cost_level` | date |  | Niveau des coûts du loyer précédent: Les hausses de coûts sont compensées jusqu'à ce jour. |
| `initial_form_previous_flat` | monetary |  | Frais accessoires précédents au forfait |
| `initial_form_previous_index_id` | → `l10n_ch.price.index` |  | Indice des prix du loyer précédent |
| `initial_form_previous_lease_id` | → `atrion.lease` |  | Bail précédent: Le bail de l'objet avant celui-ci ; la formule reprend son dernier loyer. *(calculé)* |
| `initial_form_previous_net` | monetary |  | Loyer net précédent |
| `initial_form_previous_rate` | float |  | Taux d'intérêt de référence du loyer précédent (%) |
| `initial_form_previous_since` | date |  | Loyer précédent depuis |
| `initial_form_previous_until` | date |  | Loyer précédent jusqu'au |
| `initial_form_reason` | selection |  | Pourquoi à vérifier *(calculé)* |
| `initial_form_reservations` | text |  | Réserves: Pour des hausses ultérieures, du bail précédent ou de la dernière adaptation. |
| `initial_form_state` | selection |  | Formule officielle: Formule officielle pour le loyer initial (art. 270 al. 2 CO). Dépassée : le bail n'est plus tel que l'indique la formule classée, par exemple le loyer, le début ou un locataire. *(calculé)* |
| `initial_form_subsidies` | selection |  | Subventions pour améliorations: Seulement si le loyer augmente en raison d'améliorations à plus-value : si des subventions ont été reçues. |
| `invoice_address` | text |  | Adresse pour les factures *(calculé)* |
| `invoice_contact_for_id` | → `atrion.party` |  | Contact pour les factures valable pour: Le locataire pour lequel le contact a été choisi : un locataire suivant ne le reprend pas. |
| `invoice_contact_id` | → `res.partner` |  | Contact pour les factures |
| `invoice_to` | selection | oui | Factures à: Adresse du locataire : son adresse de facturation, sinon celle des lettres. |
| `joint_liability` | boolean |  | Responsabilité solidaire: Les membres d'une communauté, p. ex. un couple, répondent chacun de tout le loyer. |
| `lease_type_code` | char |  | Code du type de bail: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. *(calculé)* |
| `lease_type_id` | → `atrion.master.lease.type` | oui | Type de bail: Sans indication, proposé selon le type et l’usage de l’objet. |
| `lessor_id` | → `atrion.party` |  | Bailleur: Propriétaire de l’immeuble qui est bailleur au début du bail. *(calculé)* |
| `main_lease_id` | → `atrion.lease` |  | Bail principal: Le bail auquel celui-ci est lié, p. ex. celui de l’appartement pour une place de parc. |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `min_end_landlord` | date |  | Fin au plus tôt pour le bailleur: Durée minimale : le bailleur peut mettre fin au bail au plus tôt ce jour-là. |
| `min_end_tenant` | date |  | Fin au plus tôt pour le locataire: Durée minimale : le locataire peut mettre fin au bail au plus tôt ce jour-là. |
| `needs_successor` | boolean |  | Résilié, sans successeur *(calculé)* |
| `note` | text |  | Remarque |
| `notice_dates` | char |  | Termes de résiliation: Jours de l’année pour lesquels le bail peut être résilié, p. ex. 31.3., 30.6., 30.9. ; vide : chaque fin de mois. |
| `notice_months` | integer |  | Délai de résiliation (mois): Proposé par le type de bail. |
| `notice_weeks` | integer |  | Délai de résiliation (semaines): Au lieu de mois, p. ex. pour une place de parc. |
| `number` | char |  | Numéro: Numéro de l’objet et numéro courant, p. ex. 12/101-3 pour le troisième bail. Jamais attribué deux fois ; il reste quand le numéro de l’objet change. |
| `occupancy_ids` | ⇇ `atrion.occupancy` |  | Occupation |
| `option_count` | integer |  | Combien de fois |
| `option_date` | date |  | Prolonge dès le: Le jour à partir duquel l'option prolonge le bail. |
| `option_kind` | selection |  | Option de prolongation |
| `option_months` | integer |  | Prolongation de (mois) |
| `option_until` | date |  | À exercer jusqu'au: Le dernier jour où le locataire peut exercer l'option. |
| `persons` | integer |  | Nombre de personnes |
| `previous_tenant_number` | char |  | Ancien numéro de locataire: Numéro du locataire dans l’ancien système, uniquement pour la recherche. |
| `property_id` | → `atrion.property` |  | Immeuble |
| `purpose` | char |  | Usage prévu |
| `rent_ids` | ⇇ `atrion.lease.rent` |  | Loyers |
| `rent_step_warning` | text |  | Loyers convenus d'avance: Pourquoi les hausses convenues d'avance ne seraient pas valables (art. 269c CO). *(calculé)* |
| `room_ids` | ⇇ `atrion.lease.room` |  | Annexes à usage exclusif |
| `secondary_lease_ids` | ⇇ `atrion.lease` |  | Baux liés |
| `separately_terminable` | boolean |  | Résiliable séparément: Si ce bail lié peut finir sans son bail principal. |
| `several_liable` | boolean |  | Plusieurs responsables: Le locataire compte plusieurs membres solidairement responsables, ou il y a un cautionnement. *(calculé)* |
| `shared_facility_ids` | ⇄ `atrion.master.shared.facility` |  | À usage commun |
| `state` | selection | oui | Statut |
| `status` | selection |  | Statut aujourd'hui: Le statut avec la résiliation : résilié depuis la résiliation jusqu'au dernier jour. |
| `successor_id` | → `atrion.lease` |  | Successeur: Le prochain bail de l'objet après la fin de celui-ci, aussi à l'état de brouillon. *(calculé)* |
| `tenancy_ids` | ⇇ `atrion.lease.tenancy` |  | Locataires |
| `tenant_id` | → `atrion.party` |  | Locataire: Le locataire aujourd’hui ; avant le début du bail le premier, après sa fin le dernier. *(calculé)* |
| `tenant_membership_ids` | ⇄ `atrion.party.membership` |  | Membres: Qui fait partie du locataire aujourd'hui, avant le début du bail au premier jour. *(calculé)* |
| `tenant_type_code` | char |  | Type du locataire: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. *(calculé)* |
| `tenant_uid` | char |  | IDE du locataire: Numéro d'identification des entreprises (IDE), CHE-123.456.789. Conservé dans l'identifiant CH_EN. *(calculé)* |
| `termination_hint` | text |  | Remarque sur les baux liés: Quel bail lié continue seul après une résiliation. *(calculé)* |
| `termination_id` | → `atrion.lease.termination` |  | Résiliation: La résiliation en vigueur ; vide s’il n’y en a pas ou si elle est retirée. *(calculé)* |
| `termination_ids` | ⇇ `atrion.lease.termination` |  | Résiliations |
| `unit_address_proposed` | boolean |  | Adresse de l'immeuble proposée: Le locataire habite l'immeuble depuis le début du bail, mais les lettres vont ailleurs. *(calculé)* |
| `unit_id` | → `atrion.unit` | oui | Objet |
| `unit_name` | char |  | Désignation de l’objet |
| `unit_note` | text |  | Note sur l’objet |
| `vat_option` | boolean |  | Option TVA: Option TVA exercée aujourd'hui : le bail court, et lui-même ainsi que son immeuble sont soumis à l'option. *(calculé)* |
| `vat_option_end` | date |  | Option TVA jusqu'au |
| `vat_option_possible` | boolean |  | Option TVA possible *(calculé)* |
| `vat_option_start` | date |  | Option TVA dès: Proposé d'après l'immeuble : le début du bail, si l'option TVA de l'immeuble est exercée ce jour-là. Pas pour les baux d'habitation. |


### atrion.lease.tenancy

atrion : locataire d’un bail. Module `atrion_contracts`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `correction_note` | text |  | Note de correction |
| `date_end` | date |  | Locataire jusqu’au: Dernier jour de validité ; vide tant que la période est ouverte. |
| `date_start` | date | oui | Locataire dès le |
| `is_current` | boolean |  | Actuel: Valable aujourd'hui. *(calculé)* |
| `is_first` | boolean |  | Premier locataire *(calculé)* |
| `lease_id` | → `atrion.lease` | oui | Bail |
| `party_id` | → `atrion.party` | oui | Locataire: Une personne, une entreprise ou une communauté, p. ex. un couple. |
| `reason` | char |  | Motif: Pourquoi le bail est passé à ce locataire, p. ex. séparation. |


### atrion.lease.rent

atrion : loyer d'un bail. Module `atrion_contracts`, hérite de `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.lease.rent.basis.mixin`, `atrion.public.id.mixin`, `atrion.rent.mixin`, `atrion.time.slice.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif: Inactif : prévu pour un jour après la fin du bail. |
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `charges` | monetary |  | Frais accessoires: Frais accessoires par mois, en acompte et au forfait. |
| `company_id` | → `res.company` |  | Entreprise |
| `correction_note` | text |  | Note de correction |
| `cost_date` | date |  | Niveau des coûts: Jusqu'à ce jour, le loyer couvre les hausses de coûts. |
| `cost_date_possible` | date |  | Niveau des coûts possible |
| `cost_ids` | ⇇ `atrion.lease.rent.cost` |  | Frais accessoires mentionnés dans le bail |
| `currency_id` | → `res.currency` |  | Devise *(calculé)* |
| `date_end` | date |  | Valable jusqu'au: Dernier jour de validité ; vide tant que la période est ouverte. |
| `date_start` | date | oui | Valable dès |
| `due_label` | char |  | Échéance *(calculé)* |
| `due_months` | char |  | Dû aux mois: P. ex. 1, 4, 7, 10 ; vide : chaque mois. |
| `gross` | monetary |  | Loyer brut: Loyer net et frais accessoires par mois. |
| `has_reservation` | boolean |  | Avec réserve |
| `index_base_month` | date |  | Base de l'indice: Le mois dont l'indice vaut 100 points. |
| `index_base_month_possible` | date |  | Base de l'indice possible |
| `index_label` | char |  | Indice des prix à la consommation *(calculé)* |
| `index_label_possible` | char |  | Indice des prix possible *(calculé)* |
| `index_month` | date |  | Mois de l'indice: Mois de l'indice des prix sur lequel le loyer est fondé. |
| `index_month_possible` | date |  | Mois de l'indice possible |
| `index_value` | float |  | État de l'indice |
| `index_value_possible` | float |  | État de l'indice possible |
| `is_contested` | boolean |  | Contesté: Le locataire conteste ce loyer. |
| `is_current` | boolean |  | Actuel: Valable aujourd'hui. *(calculé)* |
| `is_proposal` | boolean |  | Proposé: Repris du loyer théorique de l'objet, pas encore vérifié. |
| `is_step` | boolean |  | Convenu d'avance: Un échelon d'un loyer échelonné fixé par le bail lui-même (art. 269c CO). |
| `lease_id` | → `atrion.lease` | oui | Bail |
| `lease_state` | selection |  | Statut du bail *(calculé)* |
| `line_ids` | ⇇ `atrion.lease.rent.line` |  | Composantes |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `net` | monetary |  | Loyer net: Loyer net par mois, rabais déduits. |
| `net_before_personal` | monetary |  | Loyer net avant le rabais personnel: Base d'une adaptation, et loyer net si un autre locataire reprend le bail. *(calculé)* |
| `net_per_m2_year` | monetary |  | Net par m² et an: Loyer net annuel divisé par la surface de l'objet ; vide sans surface. *(calculé)* |
| `note` | char |  | Remarque |
| `property_id` | → `atrion.property` |  | Immeuble |
| `reason` | selection | oui | Motif |
| `reference_rate` | float |  | Taux d'intérêt de référence (%): Taux d'intérêt de référence sur lequel le loyer est fondé. |
| `reference_rate_possible` | float |  | Taux de référence possible (%): Seulement s'il diffère de celui sur lequel le loyer est fondé. |
| `reservation` | text |  | Réserve: Ce que le bailleur se réserve, en francs ou en pour cent du loyer (art. 18 OBLF). |
| `reservation_notice` | text |  | Réserve du bailleur: Où il serait possible d'aller au-delà de ce que le loyer exploite. *(calculé)* |
| `state` | selection | oui | Statut |
| `step_warning` | text |  | Loyers convenus d'avance: Pourquoi les hausses convenues d'avance ne seraient pas valables (art. 269c CO). *(calculé)* |
| `target_difference` | monetary |  | Écart avec le loyer théorique: Loyer net moins celui du loyer théorique au début du bail ; seulement pour le premier loyer. *(calculé)* |
| `unit_id` | → `atrion.unit` |  | Objet |


### atrion.lease.rent.line

atrion : composante du loyer d'un bail. Module `atrion_contracts`, hérite de `atrion.rent.line.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `amount` | monetary | oui | Montant par mois: CHF par mois, jamais négatif : un rabais est déduit par sa composante. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `component_id` | → `atrion.master.rent.component` | oui | Composante |
| `currency_id` | → `res.currency` |  | Devise *(calculé)* |
| `rent_id` | → `atrion.lease.rent` | oui | Loyer |
| `sequence` | integer |  | Séquence |


### atrion.lease.rent.cost

atrion : frais accessoire mentionné dans un bail. Module `atrion_contracts`, hérite de `atrion.rent.part.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `amount` | monetary |  | Montant par mois: D'un forfait, si le bail en indique un pour chaque frais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `billing` | selection | oui | Facturation: En acompte avec décompte annuel, ou au forfait. |
| `company_id` | → `res.company` |  | Entreprise |
| `cost_id` | → `atrion.master.ancillary.cost` | oui | Frais accessoire |
| `currency_id` | → `res.currency` |  | Devise *(calculé)* |
| `rent_id` | → `atrion.lease.rent` | oui | Loyer |
| `sequence` | integer |  | Séquence |


### atrion.lease.deposit

atrion : garantie d'un bail. Module `atrion_contracts`, hérite de `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.never.delete.mixin`, `atrion.public.id.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `account_number` | char |  | IBAN ou compte |
| `active` | boolean |  | Actif |
| `amount_agreed` | monetary | oui | Montant convenu: Pour les habitations, au plus trois loyers bruts des baux couverts ; les parts sociales d'une coopérative ne comptent pas. |
| `amount_landlord` | monetary |  | Au bailleur |
| `amount_paid` | monetary |  | Montant fourni |
| `amount_tenant` | monetary |  | Au locataire |
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `covered_lease_ids` | ⇄ `atrion.lease` |  | Couvre aussi: Baux liés à celui-ci que la garantie couvre aussi, p. ex. celui de la place de parc. |
| `currency_id` | → `res.currency` |  | Devise *(calculé)* |
| `date_paid` | date |  | Fournie le: Jour du dernier versement ou de la garantie ; vide si personne ne le connaît. |
| `date_released` | date |  | Garantie libérée le |
| `deposit_type` | selection | oui | Type: L'argent ou les papiers-valeurs doivent être déposés auprès d'une banque, sur un compte ou un dépôt au nom du locataire (art. 257e al. 1 CO), aussi une garantie en espèces. |
| `has_linked_leases` | boolean |  | A des baux liés *(calculé)* |
| `institution_id` | → `atrion.party` |  | Banque ou assurance |
| `lease_id` | → `atrion.lease` | oui | Bail |
| `lease_state` | selection |  | Statut du bail *(calculé)* |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `note` | text |  | Remarque |
| `outstanding` | boolean |  | Garantie en suspens: Le bail est en cours ou va commencer et la garantie n'est pas entièrement fournie. *(calculé)* |
| `over_limit` | boolean |  | Au-dessus du maximum *(calculé)* |
| `over_limit_reason` | text |  | Motif du dépassement du maximum |
| `policy_number` | char |  | Numéro de police ou de garantie |
| `property_id` | → `atrion.property` |  | Immeuble |
| `state` | selection |  | Statut |
| `tenant_id` | → `atrion.party` |  | Locataire: Le locataire aujourd’hui ; avant le début du bail le premier, après sa fin le dernier. *(calculé)* |
| `to_release` | boolean |  | Garantie à libérer: Le bail a pris fin et ce qui a été fourni n'est pas encore libéré. Les parts sociales sont remboursées selon les statuts de la coopérative. *(calculé)* |
| `unit_id` | → `atrion.unit` |  | Objet *(calculé)* |


### atrion.lease.guarantee

atrion : cautionnement d'un bail. Module `atrion_contracts`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `amount` | monetary |  | Montant: Montant maximal garanti par la caution ; 0 si aucun montant n'est convenu. |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `correction_note` | text |  | Note de correction |
| `currency_id` | → `res.currency` |  | Devise *(calculé)* |
| `date_end` | date |  | Valable jusqu'au: Dernier jour de validité ; vide tant que la période est ouverte. |
| `date_start` | date | oui | Valable dès |
| `end_reason_id` | → `atrion.master.guarantee.end.reason` |  | Motif de fin |
| `is_current` | boolean |  | Actuel: Valable aujourd'hui. *(calculé)* |
| `is_ended` | boolean |  | Terminé: Son dernier jour est passé. *(calculé)* |
| `lease_id` | → `atrion.lease` | oui | Bail |
| `note` | char |  | Remarque |
| `party_id` | → `atrion.party` | oui | Caution: La personne, l'entreprise ou la communauté qui se porte garante du locataire ; pas le locataire. |


### atrion.lease.termination

atrion : résiliation d’un bail. Module `atrion_contracts`, hérite de `atrion.import.mixin`, `atrion.never.delete.mixin`, `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `address_ids` | ⇄ `res.partner` |  | Nouvelles adresses |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `date_earliest` | date |  | Prochain terme ordinaire: Premier jour possible selon le délai, les termes de résiliation et la durée minimale. |
| `date_end` | date | oui | Résilié pour le: Dernier jour du bail. |
| `date_received` | date |  | Reçue le: Jour de la réception de la résiliation ; le délai court dès ce jour. D’un commun accord : le jour de l’accord. |
| `date_received_partner` | date |  | Reçue par le partenaire le: Logement de famille : le bailleur notifie la résiliation séparément au conjoint ou partenaire (art. 266n CO). |
| `date_returned` | date |  | Objet restitué le |
| `date_sent` | date |  | Envoyée le |
| `date_withdrawn` | date |  | Retirée le |
| `justification` | char |  | Justification |
| `kind` | selection | oui | Type |
| `lease_id` | → `atrion.lease` | oui | Bail |
| `official_form` | selection |  | Formule officielle utilisée: Le bailleur résilie les habitations et locaux commerciaux au moyen de la formule du canton, sinon la résiliation est nulle (art. 266l et 266o CO). |
| `partner_consent` | selection |  | Consentement du partenaire: Logement de famille : le locataire ne résilie qu’avec le consentement exprès du conjoint ou partenaire (art. 266m CO). |
| `reason_id` | → `atrion.master.lease.termination.reason` | oui | Motif de résiliation |
| `terminated_by` | selection | oui | Résilié par |
| `withdrawal_reason` | char |  | Motif du retrait |


### atrion.lease.room

atrion : local annexe dans un bail. Module `atrion_contracts`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `area_m2` | float |  | Surface (m²) |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `lease_id` | → `atrion.lease` | oui | Bail |
| `number` | char |  | Numéro: Numéro du local, p. ex. K 05. |
| `room_type_id` | → `atrion.master.ancillary.room.type` | oui | Type |
| `sequence` | integer |  | Séquence |


### atrion.lease.deadline

atrion : échéance d’un bail. Module `atrion_contracts`, hérite de `atrion.chosen.mandates.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `date` | date |  | Date |
| `is_repeated` | boolean |  | Déjà dit par une autre ligne |
| `kind` | selection |  | Type (par partie) |
| `lease_id` | → `atrion.lease` |  | Bail |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `property_id` | → `atrion.property` |  | Immeuble |
| `shown_kind` | selection |  | Type |
| `tenant_id` | → `atrion.party` |  | Locataire: Le locataire aujourd’hui ; avant le début du bail le premier, après sa fin le dernier. *(calculé)* |
| `unit_id` | → `atrion.unit` |  | Objet |


### atrion.occupancy

atrion : occupation d'un objet. Module `atrion_contracts, atrion_properties`, hérite de `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `available_from` | date |  | Libre dès: Dès quand l'objet peut être loué, pour la commercialisation. |
| `company_id` | → `res.company` |  | Entreprise |
| `counts_vacant` | boolean |  | Compte comme vacant: Compte dans le taux de vacance. *(calculé)* |
| `date_end` | date |  | Valable jusqu'au: Dernier jour de validité ; vide tant que la période est ouverte. |
| `date_start` | date | oui | Valable dès |
| `duration_days` | integer |  | Durée (jours): Jours jusqu'à aujourd'hui ou jusqu'à la fin. *(calculé)* |
| `is_current` | boolean |  | Actuel: Valable aujourd'hui. *(calculé)* |
| `kind` | selection | oui | Type: Ce qui occupe l'objet : rien (vacance) ou un bail. |
| `lease_id` | → `atrion.lease` |  | Bail |
| `mandate_id` | → `atrion.mandate` |  | Mandat *(calculé)* |
| `note` | char |  | Remarque |
| `origin` | selection | oui | Origine: Comment l'occupation est née. |
| `planned_end` | date |  | Prévu jusqu'au: Vacance temporaire, p. ex. rénovation jusqu'au 30 juin. |
| `property_id` | → `atrion.property` |  | Immeuble |
| `unit_id` | → `atrion.unit` | oui | Objet |
| `vacancy_reason_id` | → `atrion.master.vacancy.reason` |  | Motif de vacance |


### atrion.rent.roll

atrion : état locatif. Module `atrion_contracts`, hérite de `atrion.chosen.mandates.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `area_m2` | float |  | Surface (m²) |
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `charges` | monetary |  | Frais accessoires |
| `company_id` | → `res.company` |  | Entreprise |
| `currency_id` | → `res.currency` |  | Devise *(calculé)* |
| `date_end` | date |  | Résilié pour le |
| `date_start` | date |  | Début du bail |
| `day` | date |  | Date de référence |
| `difference` | monetary |  | Écart avec le loyer théorique: Loyer net moins loyer net théorique ; vide si l'un des deux manque. |
| `gross` | monetary |  | Loyer brut |
| `lease_id` | → `atrion.lease` |  | Bail |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `net` | monetary |  | Loyer net |
| `net_per_m2_year` | monetary |  | Net par m² et an |
| `number` | char |  | Numéro de l'objet |
| `number_sort` | integer |  | Numéro (pour le tri) |
| `property_id` | → `atrion.property` |  | Immeuble |
| `reason_is_state` | boolean |  | Le motif dit la même chose que le statut *(calculé)* |
| `reference_rate` | float |  | Taux d'intérêt de référence (%) |
| `rent_id` | → `atrion.lease.rent` |  | Loyer |
| `rooms` | float |  | Pièces |
| `state` | selection |  | Statut |
| `target_net` | monetary |  | Loyer net théorique |
| `target_rent_id` | → `atrion.unit.target.rent` |  | Loyer théorique |
| `tenant_id` | → `atrion.party` |  | Locataire |
| `tenant_since` | date |  | Locataire depuis |
| `unit_id` | → `atrion.unit` |  | Objet |
| `unit_type_id` | → `atrion.master.unit.type` |  | Type d'objet |
| `vacancy_reason_id` | → `atrion.master.vacancy.reason` |  | Motif de vacance |
| `vacant_since` | date |  | Vacant depuis |


## Formules cantonales

Les formules officielles pour le loyer initial et les règles qui disent où elles sont obligatoires : par canton, district ou commune et par utilisation, avec un début et une fin.

### atrion.lease.form

atrion : formule cantonale de loyer initial. Module `atrion_lease_forms`, hérite de `atrion.master.locked.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `approved_on` | date |  | Approuvé le: Jour où le canton a approuvé la formule propre d'atrion ; elle n'est pas utilisée avant. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `canton_id` | → `res.country.state` | oui | Canton |
| `checksum` | char | oui | SHA-256: Du fichier officiel ; un autre n'est pas utilisé. |
| `code` | char | oui | Code: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. |
| `delivery` | selection | oui | Livraison: Si le fichier est livré avec atrion, doit être placé sur le serveur jusqu'à l'accord du canton, ou est une formule propre à atrion que le canton doit approuver. |
| `file_name` | char | oui | Nom du fichier |
| `file_state` | selection |  | Fichier sur ce serveur *(calculé)* |
| `language` | selection | oui | Langue |
| `layout` | char | oui | Mise en page: Quel emplacement du PDF reçoit quelle valeur ; ne change qu'avec les champs du formulaire. |
| `locked` | boolean |  | Verrouillé: Livré avec atrion et en lecture seule : atrion s'appuie sur ses codes. *(calculé)* |
| `name` | char | oui | Nom |
| `name_translations` | html |  | Traductions: Le nom dans chaque langue active. *(calculé)* |
| `sequence` | integer |  | Séquence |
| `source_url` | char | oui | Source |
| `valid_from` | date | oui | Valable dès: Pour les baux signés dès ce jour. |
| `valid_to` | date |  | Valable jusqu'au: Dernier jour de signature ; vide tant qu'il n'y a pas de version plus récente. |
| `version` | char | oui | Version: Comme la formule ou le canton la nomme. |


### atrion.lease.form.duty

atrion : formule de loyer initial obligatoire. Module `atrion_lease_forms`, hérite de `atrion.master.locked.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `canton_id` | → `res.country.state` | oui | Canton |
| `code` | char | oui | Code: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. |
| `district_bfs` | integer |  | District (numéro OFS): Vide : tous les districts. |
| `district_id` | → `l10n_ch.district` |  | District *(calculé)* |
| `form_state` | selection |  | Formule aujourd'hui *(calculé)* |
| `locked` | boolean |  | Verrouillé: Livré avec atrion et en lecture seule : atrion s'appuie sur ses codes. *(calculé)* |
| `municipality_bfs` | integer |  | Commune (numéro OFS): Vide : toutes les communes. |
| `municipality_id` | → `l10n_ch.municipality` |  | Commune *(calculé)* |
| `name` | char | oui | Nom |
| `name_translations` | html |  | Traductions: Le nom dans chaque langue active. *(calculé)* |
| `rooms_from` | integer |  | Pièces de: Les demi-pièces ne comptent pas : 3.5 pièces font 3. |
| `rooms_to` | integer |  | Pièces à |
| `sequence` | integer |  | Séquence |
| `source` | char | oui | Source juridique |
| `source_url` | char | oui | Source |
| `usage_id` | → `atrion.master.unit.usage` | oui | Utilisation |
| `valid_from` | date |  | Signé dès: Premier jour de signature ; vide : avant le début de la liste d'atrion. |
| `valid_to` | date |  | Signé jusqu'au: Dernier jour de signature ; vide : jusqu'à ce que le canton le change. |
| `yearly` | boolean |  | Décidé chaque année |


## Documents

Les fichiers eux-mêmes se trouvent dans `documents.document` d'Odoo. atrion ajoute le type de document, le lien avec les enregistrements, les documents requis et manquants, les modèles avec leurs versions validées et les annexes.

### atrion.document.type

atrion : type de document. Module `atrion_documents, atrion_inbox`, hérite de `atrion.master.locked.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `allow_building` | boolean |  | Bâtiment |
| `allow_lease` | boolean |  | Bail |
| `allow_mandate` | boolean |  | Mandat |
| `allow_party` | boolean |  | Partie |
| `allow_property` | boolean |  | Immeuble |
| `allow_unit` | boolean |  | Objet |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `code` | char | oui | Code: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. |
| `has_validity` | boolean |  | A une validité: Les documents de ce type ont en général une date de fin, p. ex. un contrat ou une police d’assurance. |
| `locked` | boolean |  | Verrouillé: Livré avec atrion et en lecture seule : atrion s'appuie sur ses codes. *(calculé)* |
| `name` | char | oui | Nom |
| `name_translations` | html |  | Traductions: Le nom dans chaque langue active. *(calculé)* |
| `needs_level` | selection |  | Nécessite: L’enregistrement auquel un document reçu doit être classé, p. ex. une résiliation à un objet ; vide : n’importe lequel. |
| `needs_party` | boolean |  | Nécessite une partie: P. ex. une résiliation, mais pas une police d’assurance. |
| `retention_years` | integer | oui | Conservation (années): Années complètes pendant lesquelles un document est conservé après sa date, sa validité et son classement ; la durée du mandat s’applique si elle est plus longue. 0 : conservé définitivement. |
| `sequence` | integer |  | Séquence |


### atrion.document.link

atrion : enregistrement auquel appartient un document. Module `atrion_documents`, hérite de `atrion.history.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `document_id` | → `documents.document` | oui | Document |
| `name` | char |  | Nom *(calculé)* |
| `res_id` | many2one_reference | oui | Enregistrement |
| `res_model` | char | oui | Modèle |


### atrion.document.target

atrion : document requis. Module `atrion_documents`, hérite de `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `document_type_id` | → `atrion.document.type` | oui | Type de document |
| `has_validity` | boolean |  | A une validité: Les documents de ce type ont en général une date de fin, p. ex. un contrat ou une police d’assurance. *(calculé)* |
| `kind` | selection | oui | Type d’enregistrement |
| `notice_days` | integer | oui | Préavis (jours): Nombre de jours avant la fin de validité à partir duquel atrion demande le document suivant. |
| `sequence` | integer |  | Séquence |


### atrion.document.gap

atrion : document manquant. Module `atrion_documents`, hérite de `atrion.chosen.mandates.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `company_id` | → `res.company` |  | Entreprise |
| `deadline` | date |  | Délai |
| `document_id` | → `documents.document` |  | Dernier document |
| `document_type_id` | → `atrion.document.type` |  | Type de document |
| `kind` | selection |  | Type d’enregistrement |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `property_id` | → `atrion.property` |  | Immeuble |
| `record_name` | char |  | Enregistrement *(calculé)* |
| `requestee_id` | → `res.partner` |  | Demandé à |
| `res_id` | integer |  | ID de l’enregistrement |
| `state` | selection |  | Statut |
| `target_id` | → `atrion.document.target` |  | Document requis |
| `valid_until` | date |  | Valable jusqu'au |


### atrion.document.template

atrion : modèle de document. Module `atrion_documents`, hérite de `atrion.archive.mixin`, `atrion.document.template.content`, `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `body_de` | html |  | Texte (allemand): HTML. Un champ est <span class="o_atrion_placeholder" data-oe-expression="KEY"></span>, une section affichée seulement si KEY a une valeur ou est vrai est <div class="o_atrion_section" data-oe-expression="KEY">…</div> ; les clés viennent de document_template.placeholders. |
| `body_en` | html |  | Texte (anglais): Comme le texte allemand ; s'il est vide, le texte allemand est utilisé. |
| `body_fr` | html |  | Texte (français): Comme le texte allemand ; s'il est vide, le texte allemand est utilisé. |
| `body_it` | html |  | Texte (italien): Comme le texte allemand ; s'il est vide, le texte allemand est utilisé. |
| `document_type_id` | → `atrion.document.type` | oui | Type de document |
| `enclosure_ids` | ⇄ `atrion.document.enclosure` |  | Annexes: Fichiers PDF qui suivent le texte, p. ex. les conditions générales ; le texte les cite avec le champ document.enclosures. |
| `layout` | selection | oui | Mise en page |
| `lease_type_ids` | ⇄ `atrion.master.lease.type` |  | Pour les types de bail: Les baux pour lesquels le modèle est proposé ; vide : tous. |
| `model` | selection | oui | Modèle pour: Le type d'enregistrement qui remplit le modèle ; il détermine les champs. |
| `name` | char | oui | Nom |
| `released_version_id` | → `atrion.document.template.version` |  | En usage *(calculé)* |
| `state` | selection | oui | Statut |
| `subject_de` | char |  | Objet (allemand): Titre du document ; à défaut, le nom. |
| `subject_en` | char |  | Objet (anglais): Titre du document ; à défaut, le nom. |
| `subject_fr` | char |  | Objet (français): Titre du document ; à défaut, le nom. |
| `subject_it` | char |  | Objet (italien): Titre du document ; à défaut, le nom. |
| `version` | integer | oui | Version: Numéro du texte de travail ; une modification après la validation commence le suivant. |
| `version_ids` | ⇇ `atrion.document.template.version` |  | Versions validées |


### atrion.document.template.version

atrion : version validée d'un modèle de document. Module `atrion_documents`, hérite de `atrion.document.template.content`, `atrion.history.mixin`, `atrion.never.delete.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `body_de` | html |  | Texte (allemand): HTML. Un champ est <span class="o_atrion_placeholder" data-oe-expression="KEY"></span>, une section affichée seulement si KEY a une valeur ou est vrai est <div class="o_atrion_section" data-oe-expression="KEY">…</div> ; les clés viennent de document_template.placeholders. |
| `body_en` | html |  | Texte (anglais): Comme le texte allemand ; s'il est vide, le texte allemand est utilisé. |
| `body_fr` | html |  | Texte (français): Comme le texte allemand ; s'il est vide, le texte allemand est utilisé. |
| `body_it` | html |  | Texte (italien): Comme le texte allemand ; s'il est vide, le texte allemand est utilisé. |
| `document_type_id` | → `atrion.document.type` | oui | Type de document |
| `enclosure_ids` | ⇄ `atrion.document.enclosure` |  | Annexes: Fichiers PDF qui suivent le texte, p. ex. les conditions générales ; le texte les cite avec le champ document.enclosures. |
| `layout` | selection | oui | Mise en page |
| `model` | selection | oui | Modèle pour: Le type d'enregistrement qui remplit le modèle ; il détermine les champs. |
| `name` | char | oui | Nom |
| `number` | integer | oui | Version |
| `subject_de` | char |  | Objet (allemand): Titre du document ; à défaut, le nom. |
| `subject_en` | char |  | Objet (anglais): Titre du document ; à défaut, le nom. |
| `subject_fr` | char |  | Objet (français): Titre du document ; à défaut, le nom. |
| `subject_it` | char |  | Objet (italien): Titre du document ; à défaut, le nom. |
| `template_id` | → `atrion.document.template` | oui | Modèle |


### atrion.document.enclosure

atrion : annexe de documents générés. Module `atrion_documents`, hérite de `atrion.archive.mixin`, `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `edition` | char | oui | Édition: Année ou date de l'édition, p. ex. 2026. |
| `file` | binary | oui | Fichier (PDF) |
| `in_use` | boolean |  | En usage: Un modèle validé l'utilise : elle ne change plus. *(calculé)* |
| `language` | selection |  | Langue: Seulement pour les textes dans cette langue ; vide : pour tous. |
| `name` | char | oui | Titre |
| `pages` | integer |  | Pages |
| `version_ids` | ⇄ `atrion.document.template.version` |  | Versions validées qui l'utilisent |


## Protection des données

Une demande d'une personne concernée : renseignements ou effacement, avec délai, vérification de l'identité et clôture.

### atrion.privacy.request

atrion : demande d’une personne concernée. Module `atrion_privacy`, hérite de `atrion.archive.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `contact_id` | → `res.partner` | oui | Personne: Le contact qui fait la demande, une personne ou une entreprise. |
| `date_closed` | date |  | Clôturé le: Jour où la réponse a été envoyée ou la demande refusée. |
| `date_due` | date |  | À traiter jusqu’au: 30 jours après la réception ; plus tard uniquement si la personne en a été informée. |
| `date_received` | date | oui | Reçue le |
| `document_id` | → `documents.document` |  | Renseignements |
| `identity_by_id` | → `res.users` |  | Identité vérifiée par |
| `identity_check` | selection |  | Identité vérifiée au moyen de: Comment il a été vérifié que la demande vient de la personne. |
| `identity_date` | date |  | Identité vérifiée le |
| `kind` | selection | oui | Type: Ce que la personne demande : des renseignements, ou la rectification ou l’effacement de données. |
| `note` | text |  | Remarque |
| `number` | char | oui | Numéro |
| `refusal_reason` | text |  | Motif du refus |
| `result` | text |  | Résultat: Ce qui a été rectifié ou effacé, et ce qui reste pour quelle raison. |
| `sent_by` | selection |  | Mode d’envoi |
| `state` | selection | oui | Statut |
| `user_id` | → `res.users` | oui | Responsable: Reçoit l’activité à échéance. |


## Données de base

Toutes les listes de sélection ont les mêmes champs issus de `atrion.master.mixin`. Les listes verrouillées (`atrion.master.locked.mixin`) sont livrées avec atrion et ne peuvent pas être modifiées ; les programmes renvoient à leurs valeurs par `code`.

| Modèle | Description | Modifiable |
|---|---|---|
| `atrion.master.allocation.key` | atrion : clé de répartition | non, verrouillée |
| `atrion.master.ancillary.cost` | atrion : frais accessoire | non, verrouillée |
| `atrion.master.ancillary.room.type` | atrion : type d'annexe | non, verrouillée |
| `atrion.master.bank.usage` | atrion : utilisation du compte bancaire | non, verrouillée |
| `atrion.master.communication.type` | atrion : type de communication | non, verrouillée |
| `atrion.master.community.type` | atrion : type de communauté | non, verrouillée |
| `atrion.master.equipment` | atrion : équipement d'un objet | non, verrouillée |
| `atrion.master.external.number.kind` | atrion : type de numéro externe | non, verrouillée |
| `atrion.master.fit.out.standard` | atrion : standard d'aménagement | non, verrouillée |
| `atrion.master.floor` | atrion : étage | non, verrouillée |
| `atrion.master.guarantee.end.reason` | atrion : motif de fin du cautionnement d'un bail | non, verrouillée |
| `atrion.master.lease.termination.reason` | atrion : motif de résiliation d’un bail | non, verrouillée |
| `atrion.master.lease.type` | atrion : type de bail | non, verrouillée |
| `atrion.master.management.scope` | atrion : type de gérance | non, verrouillée |
| `atrion.master.mandate.type` | atrion : type de mandat | non, verrouillée |
| `atrion.master.membership.end.reason` | atrion : motif de fin d'affiliation | non, verrouillée |
| `atrion.master.membership.role` | atrion : rôle dans la partie | non, verrouillée |
| `atrion.master.mortgage.type` | atrion : type d’hypothèque | non, verrouillée |
| `atrion.master.notification.channel` | atrion : canal de notification | non, verrouillée |
| `atrion.master.ownership.form` | atrion : forme de propriété | non, verrouillée |
| `atrion.master.party.type` | atrion : type de partie | non, verrouillée |
| `atrion.master.property.type` | atrion : type d'immeuble | non, verrouillée |
| `atrion.master.relation.end.reason` | atrion : motif de fin d'une relation | non, verrouillée |
| `atrion.master.relation.type` | atrion : type de relation | non, verrouillée |
| `atrion.master.rent.component` | atrion : composante du loyer | non, verrouillée |
| `atrion.master.shared.facility` | atrion : usage commun | non, verrouillée |
| `atrion.master.team.role` | atrion : rôle dans une équipe | oui |
| `atrion.master.termination.reason` | atrion : motif de résiliation | non, verrouillée |
| `atrion.master.unit.type` | atrion : type d'objet | non, verrouillée |
| `atrion.master.unit.usage` | atrion : utilisation | non, verrouillée |
| `atrion.master.vacancy.reason` | atrion : motif de vacance | non, verrouillée |

Champs communs :

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `code` | char | oui | Code: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. |
| `default_source` | selection |  | Valeur par défaut de: D’où vient la valeur d’un objet s’il n’y a pas de dérogation ; sans valeur par défaut, elle est saisie par objet. |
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

Commune (Suisse). Module `l10n_ch_locality`, hérite de `l10n_ch.label.mixin`.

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
| `active` | boolean |  | Actif |
| `l10n_ch_bfs_number` | integer |  | Numéro OFS du canton: Numéro du canton dans la liste officielle des communes de l'Office fédéral de la statistique, p. ex. 1 pour Zurich. |
| `l10n_ch_canton_name` | char |  | Nom du canton: Nom du canton dans la langue de l’utilisateur. Vide hors de Suisse. *(calculé)* |
| `l10n_ch_district_ids` | ⇇ `l10n_ch.district` |  | Districts |
| `l10n_ch_emblem_url` | char |  | Armoiries du canton: Chemin des armoiries (SVG). Vide hors de Suisse et tant que les armoiries sont désactivées dans les paramètres. *(calculé)* |
| `l10n_ch_municipality_ids` | ⇇ `l10n_ch.municipality` |  | Communes |


### l10n_ch.locality.run

Mise à jour des localités ou communes suisses. Module `l10n_ch_locality`, hérite de `l10n_ch.register.run`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `correction_pending` | boolean |  | Adresses pas encore corrigées: Actif jusqu'à la fin du passage sur toutes les adresses, afin que la prochaine mise à jour le rattrape. |
| `count_addresses` | integer |  | Autres adresses corrigées: Adresses d'autres enregistrements que les contacts (l10n_ch.address.mixin), par exemple des immeubles. |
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

Entrée du répertoire des banques (IID). Module `l10n_ch_bank_master`, hérite de `l10n_ch.label.mixin`.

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

Mise à jour du répertoire des banques. Module `l10n_ch_bank_master`, hérite de `l10n_ch.register.run`.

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
| `source_url` | char |  | Source |
| `started_at` | datetime | oui | Démarrée |
| `state` | selection | oui | Statut |
| `trigger` | selection | oui | Déclencheur |
| `unchanged_file` | boolean |  | Même fichier que la dernière fois |
| `user_id` | → `res.users` |  | Démarrée par |


## Interface

Les modèles de l'app atrion API pour les clients, les clés, OAuth et les limites. Pour l'utilisation, voir [API](../api/index.md) et [MCP](../mcp/index.md).

### atrion.api.client

atrion : client API. Module `atrion_api, atrion_privacy`, hérite de `atrion.history.mixin`, `atrion.privacy.recipient.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `access` | selection | oui | Accès: Lecture seule : uniquement les opérations qui ne modifient rien, avec des jetons en lecture seule. |
| `active` | boolean |  | Actif |
| `all_mandates` | boolean |  | Tous les mandats: Tous les mandats, y compris ceux créés ultérieurement (reprise et exploitation). |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `code` | char | oui | Nom court: 3 à 32 caractères : lettres minuscules, chiffres et traits d'union, p. ex. abacus-export. |
| `expires_at` | date | oui | Client valable jusqu'au: Au plus un an à l'avance. Ensuite, le client est désactivé et ses jetons supprimés. |
| `expires_soon` | boolean |  | Expire bientôt *(calculé)* |
| `expiry_reminded` | boolean |  | Rappel d'expiration envoyé |
| `mandate_count` | integer |  | Nombre de mandats *(calculé)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandats: Les mandats que le client peut voir. Vide : aucun. |
| `oauth_client_id` | char |  | ID client OAuth *(calculé)* |
| `oauth_client_ids` | ⇇ `atrion.oauth.client` |  | Accès OAuth |
| `oauth_scopes` | selection | oui | Portées OAuth: Ce à quoi donnent accès les jetons obtenus via client_credentials. |
| `purpose` | text | oui | Objet |
| `recipient_area` | selection |  | Zone au lieu d’un État: Lorsque le destinataire ne s’engage que pour une zone, ou pour aucune. |
| `recipient_country_id` | → `res.country` |  | Traitement des données en: L’État dans lequel le destinataire traite des données personnelles ; les renseignements à la personne l’indiquent. |
| `recipient_incomplete` | boolean |  | État ou garantie manquants *(calculé)* |
| `recipient_safeguard` | char |  | Garantie à l’étranger: Ce qui protège les données hors de Suisse, par exemple un niveau de protection adéquat de l’État (annexe 1 OPDo) ou des clauses contractuelles types. |
| `responsible_id` | → `res.users` | oui | Responsable API |
| `user_id` | → `res.users` | oui | Utilisateur technique |


### atrion.oauth.client

atrion : client OAuth. Module `atrion_api`, hérite de `atrion.history.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif: Inactif : aucun nouveau jeton. |
| `api_client_id` | → `atrion.api.client` |  | Client API |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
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
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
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
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `client_id` | → `atrion.oauth.client` | oui | Application |
| `expires_at` | datetime | oui | Valable jusqu'au |
| `last_used_at` | datetime |  | Dernier renouvellement |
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


## Autres modèles

Tous les autres modèles, par module et par nom : relations, entrée, comptabilité, IA, Kai, contrôles de qualité, paramètres et modèles auxiliaires des registres.

### atrion.ai.closing

atrion : justificatif mensuel de la consommation IA. Module `atrion_ai`, hérite de `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `amount` | float |  | Montant CHF |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `cache_tokens` | integer |  | Dont du cache |
| `calls` | integer |  | Appels |
| `customer` | char |  | Entreprise |
| `errors` | integer |  | Erreurs |
| `input_tokens` | integer |  | Jetons d'entrée |
| `line_ids` | ⇇ `atrion.ai.closing.line` |  | Consommation de jetons |
| `markup_percent` | float |  | Majoration (%) |
| `month` | date | oui | Premier jour |
| `name` | char |  | Mois *(calculé)* |
| `output_tokens` | integer |  | Jetons de sortie |
| `pages` | integer |  | Pages |
| `purchase_amount` | float |  | Prix fournisseur CHF |


### atrion.ai.closing.line

atrion : ligne d’un justificatif mensuel de la consommation IA. Module `atrion_ai`, hérite de `atrion.history.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `amount` | float |  | Montant CHF |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `cache_tokens` | integer |  | Dont du cache |
| `calls` | integer |  | Appels |
| `closing_id` | → `atrion.ai.closing` | oui | Justificatif mensuel |
| `errors` | integer |  | Erreurs |
| `input_tokens` | integer |  | Jetons d'entrée |
| `markup_percent` | float |  | Majoration (%) |
| `model` | char |  | Modèle |
| `output_tokens` | integer |  | Jetons de sortie |
| `pages` | integer |  | Pages |
| `provider` | char |  | Fournisseur |
| `purchase_amount` | float |  | Prix fournisseur CHF |
| `use` | char |  | Utilisation |


### atrion.ai.price

atrion : prix d’un modèle d’IA. Module `atrion_ai`, hérite de `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `cache_read_price` | float |  | Lu dans le cache |
| `cache_write_price` | float |  | Écrit dans le cache |
| `charged_cache_read` | float |  | Lu dans le cache CHF *(calculé)* |
| `charged_cache_write` | float |  | Écrit dans le cache CHF *(calculé)* |
| `charged_input` | float |  | Entrée CHF *(calculé)* |
| `charged_output` | float |  | Sortie CHF *(calculé)* |
| `charged_page` | float |  | 1000 pages CHF *(calculé)* |
| `chf_rate` | float | oui | Cours en CHF: Ce que coûte une unité de la monnaie en CHF. |
| `currency` | selection | oui | Devise |
| `date_end` | date |  | Valable jusqu'au *(calculé)* |
| `date_start` | date | oui | Valable dès |
| `input_price` | float |  | Entrée |
| `markup_percent` | float | oui | Majoration (%): S’ajoute au prix du fournisseur. |
| `model` | char | oui | Modèle |
| `output_price` | float |  | Sortie |
| `page_price` | float |  | 1000 pages: Pour un modèle qui lit des documents et facture par page. |
| `provider_id` | → `atrion.ai.provider` | oui | Fournisseur |
| `used` | boolean |  | Utilisé *(calculé)* |


### atrion.ai.provider.model

atrion : modèle d'un fournisseur d'IA. Module `atrion_ai`, hérite de `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `category` | selection | oui | Catégorie: Déduite du nom ; corrigez-la si elle est fausse. |
| `listed` | boolean |  | Proposé: Le fournisseur a indiqué le modèle lors de sa dernière vérification. |
| `name` | char | oui | Modèle |
| `provider_id` | → `atrion.ai.provider` | oui | Fournisseur |
| `reasoning` | selection |  | Accepte un effort de réflexion: Vide : déduit du nom du modèle. |
| `token_parameter` | selection |  | Limite de la réponse: Le nom que l'interface donne à la limite de la réponse. Vide : déduit du nom du modèle. atrion le remplit quand le fournisseur n'accepte que l'autre nom. |
| `web_search` | selection |  | Cherche sur Internet: Vide : déduit du nom du modèle. |
| `withdrawn` | boolean |  | Plus proposé: Le fournisseur citait le modèle auparavant, mais pas lors du dernier contrôle. |


### atrion.ai.reservation

atrion : appel d'IA en cours. Module `atrion_ai`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `use_id` | → `atrion.ai.use` | oui | Utilisation |


### atrion.ai.secret

atrion : clé chiffrée d'un fournisseur d'IA. Module `atrion_ai`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `encrypted_key` | char | oui | Clé chiffrée: Jeton Fernet (Base64 compatible URL). |
| `key_version` | char |  | Clé serveur: Identifiant de la clé serveur avec laquelle le jeton a été créé. |
| `provider_id` | → `atrion.ai.provider` | oui | Fournisseur |


### atrion.ai.usage

atrion : consommation de jetons d'IA. Module `atrion_ai`, hérite de `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `cache_read_tokens` | integer |  | Jetons lus dans le cache: Partie des jetons d’entrée, avec un prix propre. |
| `cache_write_tokens` | integer |  | Jetons écrits dans le cache: Partie des jetons d’entrée, avec un prix propre. |
| `called_at` | datetime | oui | Appelé le |
| `channel` | char |  | Canal |
| `chf_rate` | float |  | Cours en CHF |
| `client` | char |  | Client API |
| `content_removed` | boolean |  | Contenu supprimé |
| `content_until` | datetime |  | Contenu conservé jusqu'au: La question, la réponse, l'erreur et l'objet de l'appel sont alors vidés ; les chiffres restent. |
| `cost` | float |  | Coûts CHF: Fixé lors de l’appel, avec la majoration de ce jour ; un prix ultérieur n’y change rien. |
| `cost_state` | selection |  | Coûts: Prix manquant : la liste des prix n’en a pas pour le fournisseur, le modèle et le jour. |
| `day` | date |  | Jour de facturation: Jour de l'appel en Suisse. Un appel enregistré après la clôture de son mois compte dans le prochain mois ouvert. |
| `duration_ms` | integer |  | Durée (ms) |
| `error` | text |  | Erreur |
| `input_tokens` | integer |  | Jetons d'entrée |
| `kind` | selection |  | Type: Chat : questions et réponses. Embedding : textes sous forme de vecteurs. Reconnaissance de texte : le texte des scans et des photos. |
| `markup_percent` | float |  | Majoration (%) |
| `model` | char | oui | Modèle |
| `output_tokens` | integer |  | Jetons de sortie |
| `pages` | integer |  | Pages: Pages de documents qu'un fournisseur a lues. |
| `price_id` | → `atrion.ai.price` |  | Prix |
| `provider_id` | → `atrion.ai.provider` | oui | Fournisseur |
| `provider_request_id` | char |  | ID de la requête chez le fournisseur |
| `purchase_cost` | float |  | Prix fournisseur CHF: Ce que le fournisseur facture, sans la majoration. |
| `record_id` | integer |  | ID de l'enregistrement |
| `record_label` | char |  | Objet: L'objet de l'appel, selon le client, p. ex. un enregistrement de l'import. |
| `record_model` | char |  | Modèle de l'enregistrement |
| `record_ref` | reference |  | Enregistrement *(calculé)* |
| `request_text` | text |  | Question: Ce que le client a envoyé au fournisseur, sans clés, coupé après 50 000 caractères. |
| `response_text` | text |  | Réponse: Ce que le fournisseur a répondu, sans clés, coupé après 50 000 caractères. |
| `source` | char |  | Source: L'application ou la fonction qui a appelé le fournisseur, p. ex. importer. |
| `status` | selection | oui | Statut |
| `total_tokens` | integer |  | Jetons |
| `use_id` | → `atrion.ai.use` | oui | Utilisation |
| `user_id` | → `res.users` | oui | Utilisateur |


### atrion.ai.use

atrion : utilisation IA. Module `atrion_ai`, hérite de `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Activée |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `by_atrion` | boolean |  | Interrogé par atrion: atrion interroge de lui-même ; pour les autres utilisations, c’est un client qui pose la question. |
| `code` | char | oui | Code |
| `daily_limit` | integer |  | Appels par jour: atrion interroge le fournisseur au plus ce nombre de fois par jour ; 0 : jamais. C'est le jour en Suisse qui compte. |
| `daily_pages` | integer |  | Pages par jour: Après ce nombre de pages lues par un fournisseur, atrion n'en envoie plus ce jour-là. 0 : pas de limite. |
| `daily_tokens` | integer |  | Jetons par jour: Après ce nombre de jetons de questions et de réponses, atrion n'interroge plus ce jour-là ; les appels en cours se terminent. 0 : pas de limite. |
| `description` | text |  | Description |
| `effective_model` | char |  | Modèle utilisé *(calculé)* |
| `effective_provider_id` | → `atrion.ai.provider` |  | Fournisseur utilisé: Le fournisseur choisi, sinon le premier fournisseur actif et joignable qui convient au type et, pour des données personnelles, peut les recevoir. Une utilisation où atrion interroge lui-même n’a que le fournisseur choisi. *(calculé)* |
| `kind` | selection | oui | Type: Chat : questions et réponses. Embedding : textes sous forme de vecteurs. Reconnaissance de texte : le texte des scans et des photos. |
| `model` | char |  | Modèle: Laisser vide pour le modèle du fournisseur. |
| `model_choice` | boolean |  | Modèles au choix *(calculé)* |
| `model_id` | → `atrion.ai.provider.model` |  | Modèle de la liste: Les modèles que le fournisseur proposait lors de sa dernière vérification. Laisser vide pour le modèle du fournisseur. *(calculé)* |
| `model_placeholder` | char |  | Modèle du fournisseur *(calculé)* |
| `name` | char | oui | Nom |
| `not_ready_reason` | selection |  | Pourquoi pas prête *(calculé)* |
| `personal_data` | boolean |  | Envoie des données personnelles: Seuls les fournisseurs autorisés à recevoir des données personnelles peuvent être choisis. |
| `provider_id` | → `atrion.ai.provider` |  | Fournisseur |
| `provider_placeholder` | char |  | Sans fournisseur choisi *(calculé)* |
| `ready` | boolean |  | Prête: Activée, un fournisseur choisi et accessible, un modèle et, si nécessaire, une clé. *(calculé)* |
| `sequence` | integer |  | Séquence |


### atrion.ai.provider

atrion : fournisseur d'IA. Module `atrion_ai, atrion_privacy`, hérite de `atrion.privacy.recipient.mixin`, `atrion.public.id.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `chat_model` | char |  | Modèle de chat |
| `chat_model_id` | → `atrion.ai.provider.model` |  | Modèle de chat de la liste *(calculé)* |
| `check_detail` | char |  | Réponse du fournisseur |
| `check_error` | char |  | Résultat de la vérification *(calculé)* |
| `check_problem` | char |  | Problème |
| `checked_at` | datetime |  | Vérifié le |
| `embedding_dimensions` | integer |  | Dimensions de l'embedding: Longueur des vecteurs du modèle d'embedding, p. ex. 1536. |
| `embedding_model` | char |  | Modèle d'embedding |
| `embedding_model_id` | → `atrion.ai.provider.model` |  | Modèle d'embedding de la liste *(calculé)* |
| `image_model` | char |  | Modèle d'image: Modèle qui crée ou lit des images, p. ex. gpt-image-2. |
| `image_model_id` | → `atrion.ai.provider.model` |  | Modèle d'image de la liste *(calculé)* |
| `key_changed_at` | datetime |  | Clé définie le |
| `key_fingerprint` | char |  | Empreinte de la clé |
| `key_hint` | char |  | La clé se termine par |
| `key_set` | boolean |  | Clé définie |
| `kind` | selection | oui | Type: Interface du fournisseur. Compatible OpenAI : tout service avec l'interface OpenAI (Mistral, Ollama, Qwen, serveurs propres) à une adresse HTTPS publique. Azure Foundry : une ressource avec n'importe lequel de ses modèles. |
| `model_count` | integer |  | Modèles trouvés *(calculé)* |
| `model_ids` | ⇇ `atrion.ai.provider.model` |  | Modèles du fournisseur |
| `name` | char | oui | Nom |
| `ocr_model` | char |  | Modèle OCR: Modèle de Mistral qui lit les scans et les photos (Document AI) : mistral-ocr-latest chez Mistral, chez Azure Foundry le nom du déploiement, p. ex. mistral-document-ai-2512. |
| `ocr_model_id` | → `atrion.ai.provider.model` |  | Modèle OCR de la liste *(calculé)* |
| `personal_data_allowed` | boolean |  | Peut recevoir des données personnelles: Le fournisseur peut recevoir des valeurs d'enregistrements. Uniquement avec un contrat de sous-traitance. |
| `recipient_area` | selection |  | Zone au lieu d’un État: Lorsque le destinataire ne s’engage que pour une zone, ou pour aucune. |
| `recipient_country_id` | → `res.country` |  | Traitement des données en: L’État dans lequel le destinataire traite des données personnelles ; les renseignements à la personne l’indiquent. |
| `recipient_incomplete` | boolean |  | État ou garantie manquants *(calculé)* |
| `recipient_safeguard` | char |  | Garantie à l’étranger: Ce qui protège les données hors de Suisse, par exemple un niveau de protection adéquat de l’État (annexe 1 OPDo) ou des clauses contractuelles types. |
| `sequence` | integer |  | Séquence |
| `speech_model` | char |  | Modèle de synthèse vocale: Modèle qui lit des textes à voix haute, p. ex. tts-1. |
| `speech_model_id` | → `atrion.ai.provider.model` |  | Modèle de synthèse vocale de la liste *(calculé)* |
| `status` | selection | oui | Statut |
| `transcription_model` | char |  | Modèle de transcription: Modèle qui transforme la parole en texte, p. ex. whisper-1. |
| `transcription_model_id` | → `atrion.ai.provider.model` |  | Modèle de transcription de la liste *(calculé)* |
| `url` | char | oui | Adresse: Adresse de l'API sans / à la fin, p. ex. https://api.openai.com/v1. Pour Azure Foundry, n'importe quelle adresse de la ressource, p. ex. https://example.services.ai.azure.com. |
| `use_ids` | ⇇ `atrion.ai.use` |  | Utilisations |


### atrion.oauth.used.token

atrion : jeton de rafraîchissement utilisé. Module `atrion_api`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `grant_id` | → `atrion.oauth.grant` | oui | Application connectée |
| `token_hash` | char | oui | Hash |


### res.users.apikeys

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_oauth` | boolean |  | Jeton OAuth: Émis par le serveur OAuth d'atrion ; seules ces clés ouvrent REST et MCP. |


### atrion.dry.run.session

atrion : essai à blanc en plusieurs lots. Module `atrion_base`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `key` | char | oui | Clé: Choisie par le client, une par essai. |
| `memory` | json |  | Mémoire: Par type, ce que ce lot de la session aurait créé. |
| `user_id` | → `res.users` | oui | Utilisateur |


### atrion.import.run

atrion : import. Module `atrion_base`, hérite de `atrion.never.delete.mixin`, `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `counts` | json |  | Enregistrements créés: Nombre d'enregistrements de chaque type créés par l'importation, tel que compté par l'importateur. |
| `counts_text` | text |  | Créés *(calculé)* |
| `date_end` | datetime |  | Terminer |
| `date_start` | datetime |  | Début |
| `importer_version` | char |  | Version de l'importateur |
| `source` | selection | oui | Source d'import: Ancien système dont proviennent les données. |
| `state` | selection | oui | Statut |
| `user_id` | → `res.users` |  | Démarré par |


### atrion.team.member

atrion : membre d'une équipe. Module `atrion_base`, hérite de `atrion.archive.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `role_id` | → `atrion.master.team.role` | oui | Rôle: Ce que la personne fait dans cette équipe. |
| `team_id` | → `atrion.team` | oui | Équipe |
| `user_id` | → `res.users` | oui | Personne |


### documents.document

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_date` | date |  | Date du document |
| `atrion_document_type_id` | → `atrion.document.type` |  | Type de document |
| `atrion_filed_at` | char |  | Classé sous l’enregistrement: Un enregistrement sous la forme «modèle,ID»: ses documents et ceux de tout ce qui en dépend. *(calculé)* |
| `atrion_filing` | selection |  | Classement: D’un document de l’entrée. Automatique : atrion l’a classé seul. Vérifié : une personne l’a classé. |
| `atrion_folder` | boolean |  | Dossier d’atrion |
| `atrion_language` | selection |  | Langue: Langue du texte généré. |
| `atrion_link_ids` | ⇇ `atrion.document.link` |  | Appartient à |
| `atrion_origin` | selection |  | Origine: Ajouté : il vient de l’extérieur. Généré : atrion l’a créé à partir d’un modèle. |
| `atrion_out_of_sight` | boolean |  | Non affiché dans Documents *(calculé)* |
| `atrion_reference` | char |  | Référence: Numéro du document, p. ex. D-2026-1042 ; identique pour toutes ses versions. |
| `atrion_reminded_for` | date |  | Rappel envoyé pour: La fin de validité, ou le délai d’une demande, qu’atrion a rappelé. |
| `atrion_retain_until` | date |  | Conservé jusqu’au: Dernier jour de la conservation ; avant, le document peut être archivé, mais pas supprimé. Vide : conservé définitivement. |
| `atrion_sender_id` | → `atrion.party` |  | Expéditeur |
| `atrion_signed` | boolean |  | Signé: La version actuelle est le scan du document signé. |
| `atrion_subject` | char |  | Appartient à: L’enregistrement le plus précis sous lequel le document est classé. *(calculé)* |
| `atrion_template_version_id` | → `atrion.document.template.version` |  | Créé à partir de: La version validée du modèle à partir de laquelle le document a été créé. |
| `atrion_text` | char |  | Nom, texte ou référence *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `atrion_valid_until` | date |  | Valable jusqu'au |
| `atrion_waiting` | boolean |  | En attente de classement: Il est arrivé et n’appartient encore à aucun enregistrement. |
| `audit_history_html` | html |  | Historique des modifications: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `is_atrion` | boolean |  | Document d’atrion |


### atrion.setting

atrion : paramètre. Module `atrion_documents, atrion_settings`, hérite de `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `category` | char | oui | Catégorie |
| `default` | char |  | Valeur par défaut: S’applique tant qu’aucune valeur n’est définie. |
| `description` | char |  | Description: Ce que fait le paramètre. |
| `is_set` | boolean |  | Valeur définie: Si l’instance a sa propre valeur ; sinon la valeur par défaut s’applique. *(calculé)* |
| `key` | char | oui | Clé: Nom fixe du paramètre, <domaine>.<nom>. |
| `maximum` | char |  | Maximum |
| `minimum` | char |  | Minimum |
| `name` | char | oui | Nom |
| `per_mandate` | boolean |  | Valeur propre par mandat: Si un mandat peut avoir sa propre valeur. |
| `sequence` | integer |  | Séquence |
| `sequence_id` | → `ir.sequence` |  | Séquence de numéros |
| `stored_value` | char |  | Valeur enregistrée |
| `type` | selection | oui | Type: Le genre de valeur qu’il accepte. |
| `value_boolean` | boolean |  | Oui *(calculé)* |
| `value_display` | char |  | Valeur *(calculé)* |
| `value_ids` | ⇇ `atrion.setting.value` |  | Valeurs des mandats |
| `value_text` | char |  | Texte *(calculé)* |


### atrion.inbox.entry

atrion : document dans l’entrée. Module `atrion_inbox`, hérite de `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `again_count` | integer |  | Nombre de relectures ce jour-là |
| `again_on` | date |  | Relu le: Le dernier jour où une personne l'a demandé. |
| `ai_model` | char |  | Reconnu par: Modèle du fournisseur d’IA. |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `attempts` | integer |  | Tentatives |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `building_id` | → `atrion.building` |  | Bâtiment |
| `candidates` | json |  | Entre en question: Les enregistrements possibles pour les données ouvertes, par champ. |
| `corrected` | boolean |  | Corrigé: Une personne a modifié ce qu’atrion avait trouvé. |
| `date` | date |  | Date |
| `document_id` | → `documents.document` | oui | Document |
| `document_type_id` | → `atrion.document.type` |  | Type de document |
| `duplicate_id` | → `documents.document` |  | Même fichier que |
| `erased` | boolean |  | Données effacées: Les données d'une personne anonymisée en ont été effacées : il n'est plus lu. |
| `error` | char |  | Erreur |
| `file_name` | char | oui | Fichier d’origine: Nom du fichier à son arrivée. |
| `filed_at` | datetime |  | Classé le |
| `filed_by_id` | → `res.users` |  | Classé par |
| `filing` | selection |  | Classement: Automatique : atrion l’a classé seul. Vérifié : une personne l’a classé. |
| `given` | json |  | Saisi à la main: Les données saisies par une personne ; atrion n’y touche pas. |
| `hint` | selection |  | Remarque |
| `identified` | boolean |  | Attesté: Plus qu’un nom mène aux enregistrements : une adresse, un numéro ou un compte. |
| `identifier_ids` | ⇇ `atrion.inbox.identifier` |  | Comptes et numéros |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `name` | char |  | Nom: Nom de fichier du document, p. ex. 2026-12-22 Résiliation Exemple.pdf. |
| `next_try_at` | datetime |  | Prochaine tentative |
| `own_name` | char |  | Nom saisi à la main |
| `page_count` | integer |  | Nombre de pages |
| `page_ids` | ⇇ `atrion.inbox.page` |  | Pages |
| `party_id` | → `atrion.party` |  | Partie |
| `property_id` | → `atrion.property` |  | Immeuble |
| `proposal` | json |  | Proposition d’atrion: Les données qu’atrion a trouvées lui-même. |
| `reading_model` | char |  | Lu par: Modèle du fournisseur d'IA qui a lu le scan ; vide : atrion l'a lu. |
| `recognised` | json |  | Données reconnues: Ce que l’IA a lu : par donnée la valeur, le passage et sa position. |
| `reference` | char |  | Référence: Numéro du document, p. ex. D-2026-1042 ; identique pour toutes ses versions. *(calculé)* |
| `replaces_id` | → `documents.document` |  | Nouvelle version de: Classé comme nouvelle version de ce document. |
| `scope` | selection |  | Concerne: Le document concerne tout l’immeuble ou tout le mandat, pas un seul objet. |
| `sender_email` | char |  | Envoyé par |
| `sender_id` | → `atrion.party` |  | Expéditeur |
| `source` | selection | oui | Reçu par |
| `starts` | integer |  | Démarrages de l'étape: Combien de fois l'étape a commencé sans se terminer. |
| `state` | selection | oui | État du traitement |
| `status` | selection |  | Statut |
| `step` | selection |  | Étape |
| `subject` | char |  | Objet |
| `task_id` | → `mail.activity` |  | Tâche |
| `thorough` | boolean |  | Relire: Une personne l'a demandé : la prochaine lecture compare plusieurs façons de lire les pages. |
| `unit_id` | → `atrion.unit` |  | Objet |
| `valid_until` | date |  | Valable jusqu'au |


### atrion.inbox.identifier

atrion : numéro de compte ou de client dans un document de l’entrée. Module `atrion_inbox`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `entry_id` | → `atrion.inbox.entry` | oui | Document |
| `kind` | selection | oui | Type |
| `value` | char | oui | Valeur |


### atrion.inbox.page

atrion : page d’un document dans l’entrée. Module `atrion_inbox`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `entry_id` | → `atrion.inbox.entry` | oui | Entrée |
| `image` | binary |  | Image |
| `number` | integer | oui | Page |
| `ratio` | float |  | Hauteur par largeur |
| `words` | json |  | Mots: [texte, gauche, haut, largeur, hauteur] de chaque mot, en parts de la largeur et de la hauteur. |


### atrion.inbox.rule

atrion : règle de l’entrée. Module `atrion_inbox`, hérite de `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `checked_count` | integer |  | Vérifié: Documents reconnus par atrion et classés par une personne. *(calculé)* |
| `document_type_id` | → `atrion.document.type` | oui | Type de document |
| `filing` | selection | oui | Classement: Classer automatiquement : sans personne, si le type, les enregistrements et les dates sont clairs. Un document qui nécessite une partie est toujours vérifié. |
| `needs_party` | boolean |  | Nécessite une partie: P. ex. une résiliation, mais pas une police d’assurance. *(calculé)* |
| `right_share` | float |  | Reconnus correctement (%): Documents vérifiés dont personne n’a modifié ce qu’atrion avait trouvé. *(calculé)* |
| `sequence` | integer |  | Séquence |
| `task` | char |  | Tâche: Ce qu’il y a à faire, p. ex. confirmer la résiliation. |
| `task_user_id` | → `res.users` |  | Tâche pour: Reçoit une tâche pour chaque document classé. |


### atrion.kai

atrion : Kai. Module `atrion_kai`, hérite de `atrion.history.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `access` | selection |  | Poser des questions *(calculé)* |
| `accounting` | boolean |  | Comptabilité: Kai lit les factures, paiements, postes ouverts et soldes pour les personnes qui ont des droits dans la comptabilité. Ce qu'il trouve est envoyé au fournisseur d'IA. |
| `areas` | char |  | Domaines *(calculé)* |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `canton` | selection |  | Canton: Le canton dont les règles comptent quand la question ne porte sur aucun immeuble. Au départ, c'est celui de l'adresse de la société. Aucun : Kai répond selon le droit fédéral et signale ce qui dépend du canton. *(calculé)* |
| `country` | selection | oui | Pays: Le pays dont le droit compte quand la question ne porte sur aucun immeuble. |
| `country_cantons` | json |  | Cantons du pays *(calculé)* |
| `created` | datetime |  | Préparé |
| `documents` | boolean |  | Documents: Kai trouve des documents et lit leur texte, avec les droits de la personne qui demande. Le texte est envoyé au fournisseur d'IA. |
| `embedding_model` | char |  | Modèle d'embedding: Le modèle du fichier qui transforme une question en nombres, avec le début de sa révision. *(calculé)* |
| `file_format` | char |  | Format *(calculé)* |
| `file_id` | integer |  | Fichier *(calculé)* |
| `has_previous` | boolean |  | Fichier précédent conservé *(calculé)* |
| `inbox` | boolean |  | Entrée et e-mails: Kai lit les documents et e-mails de l'entrée pour les personnes qui ont le rôle atrion Entrée, et les messages sur les enregistrements qu'une personne voit. Le texte est envoyé au fournisseur d'IA. |
| `mcp` | boolean |  | Kai par MCP |
| `model` | selection |  | Modèle *(calculé)* |
| `own_canton` | char |  | Canton choisi |
| `passage_count` | integer |  | Passages |
| `problem` | char |  | Pourquoi Kai ne peut pas répondre *(calculé)* |
| `records` | boolean |  | Données d'atrion: Kai consulte tout ce qu'atrion offre par MCP, par exemple les mandats, immeubles, unités, baux et locataires, avec les droits de la personne qui demande. Ce qu'il trouve est envoyé au fournisseur d'IA avec la question. |
| `sorting` | boolean |  | Trier les passages avec le modèle: Le modèle trie les 30 meilleurs passages de la première recherche avant que Kai lise les 10 meilleurs. C'est un appel de plus au fournisseur d'IA pour chaque question, avec ses coûts, et cela prend jusqu'à 8 secondes. Sans réponse à temps, l'ordre reste. |
| `source_count` | integer |  | Sources |
| `state` | selection |  | Fichier de connaissances *(calculé)* |
| `web` | boolean |  | Internet: Kai cherche sur internet lorsque ses connaissances ne suffisent pas, via OpenAI ou Azure Foundry. Le fournisseur facture chaque recherche et la transmet à son moteur de recherche ; Kai omet les personnes et les adresses. Une fois que Kai a lu des documents, des e-mails, la comptabilité ou une page d'internet, seules les questions saisies par la personne déterminent ce qui est cherché. |


### atrion.kai.house

atrion : règles internes. Module `atrion_kai`, hérite de `atrion.archive.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `date` | date | oui | État au |
| `management_unit_id` | → `atrion.management.unit` | oui | Gérance: Seules les personnes dont les équipes travaillent pour cette gérance en reçoivent des réponses. |
| `name` | char | oui | Titre |
| `text` | text | oui | Texte |
| `vectors` | json |  | Vecteurs |


### atrion.kai.message

atrion : réponse de Kai. Module `atrion_kai`, hérite de `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `answer` | json |  | Réponse: Blocs de texte, chacun avec les numéros de ses sources. |
| `answer_text` | text |  | Réponse en texte *(calculé)* |
| `asked_in` | json |  | Demandé dans: Langue, fuseau horaire et sociétés de la page. |
| `asked_on` | datetime | oui | Demandé le |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `delivered` | json |  | Tel qu'affiché: La réponse et ses sources telles que chaque canal les affiche : sans les sources dont seul le titre a été enregistré. *(calculé)* |
| `error` | char |  | Problème: Pourquoi Kai n'a pas répondu. |
| `interrupted` | boolean |  | Interrompu *(calculé)* |
| `lists` | json |  | Listes: De quels enregistrements vient un chiffre de la réponse, selon le numéro de la source : seulement leurs identifiants, ce qui a été demandé et les totaux. Ils sont relus quand quelqu'un ouvre la liste. |
| `model` | char |  | Modèle |
| `outside` | boolean |  | A lu des textes d'autres personnes: Des documents, des e-mails, la comptabilité ou des pages d'internet ont été lus : dès lors, seules les questions saisies par la personne déterminent ce qui est cherché sur internet. |
| `question_id` | → `atrion.kai.question` | oui | Question |
| `sources` | json |  | Sources: Les passages sur lesquels repose la réponse, tels qu'ils étaient alors. |
| `started_on` | datetime |  | Réponse commencée le |
| `state` | selection | oui | Statut |
| `text` | text | oui | Demandé le |


### atrion.kai.question

atrion : question à Kai. Module `atrion_kai`, hérite de `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `about_id` | many2one_reference |  | À propos de l'enregistrement: L'enregistrement depuis lequel la personne a ouvert Kai. Seulement lequel : Kai le relit pour chaque question. |
| `about_model` | char |  | À propos du modèle |
| `about_name` | char |  | Objet *(calculé)* |
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `canton` | selection |  | Canton: Le canton dont les règles comptent quand aucun immeuble ne l'indique. Aucun : tout le pays, selon le droit fédéral. |
| `country` | selection | oui | Pays: Le pays dont le droit compte. |
| `feedback` | selection |  | Feedback: La page le demande lorsque la personne archive la conversation. |
| `feedback_text` | text |  | Remarque sur la conversation: Ce qui était bon ou faux, dans les mots de la personne. |
| `message_ids` | ⇇ `atrion.kai.message` |  | Messages |
| `municipality` | selection |  | Commune: Quelles règles communales comptent quand aucun immeuble ne le dit. Aucune : Kai demande de quelle commune il s’agit là où la commune décide. |
| `name` | char | oui | Titre |
| `number` | integer | oui | Numéro |


### atrion.kai.source

atrion : source de Kai. Module `atrion_kai`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `art` | char |  | Type |
| `date` | char |  | Date |
| `date_end` | char |  | S'applique jusqu'au |
| `date_start` | char |  | S'applique dès |
| `day` | date |  | Premier jour de la date |
| `municipality` | char |  | Commune |
| `name` | char |  | Titre |
| `number` | char |  | Numéro |
| `origin` | selection |  | Origine |
| `standing` | selection |  | Statut consigné |
| `status` | selection |  | Statut *(calculé)* |
| `text` | char |  | Rechercher *(calculé)* |
| `words` | text |  | Mots |
| `year` | integer |  | Année |


### res.partner.industry

Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `code` | char |  | Code: Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. |
| `locked` | boolean |  | Verrouillé: Livré avec atrion et en lecture seule : atrion s'appuie sur ses codes. *(calculé)* |
| `name_translations` | html |  | Traductions: Le nom dans chaque langue active. *(calculé)* |
| `sequence` | integer |  | Séquence |


### l10n_ch.address.type

Type d'adresse. Module `atrion_master_data, l10n_ch_address`, hérite de `atrion.master.locked.mixin`, `l10n_ch.address.code.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `code` | char | oui | Code: Clé technique ; les interfaces s'y réfèrent pour désigner la valeur. |
| `locked` | boolean |  | Verrouillé: Livré avec atrion et en lecture seule : atrion s'appuie sur ses codes. *(calculé)* |
| `name` | char | oui | Nom |
| `name_translations` | html |  | Traductions: Le nom dans chaque langue active. *(calculé)* |
| `official_code` | char |  | Code officiel: Code de la norme suisse (eCH). |
| `partner_type` | char | oui | Type d'adresse Odoo: Valeur du champ type d'une adresse de ce type. |
| `sequence` | integer |  | Séquence |


### l10n_ch.legal.form

Forme juridique. Module `atrion_master_data, l10n_ch_company`, hérite de `atrion.master.locked.mixin`, `l10n_ch.company.code.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `code` | char | oui | Code: Clé technique ; les interfaces s'y réfèrent pour désigner la valeur. |
| `commercial_register` | boolean |  | Au registre du commerce: Formes juridiques du groupe 01, inscrites au registre du commerce. |
| `locked` | boolean |  | Verrouillé: Livré avec atrion et en lecture seule : atrion s'appuie sur ses codes. *(calculé)* |
| `name` | char | oui | Nom |
| `name_translations` | html |  | Traductions: Le nom dans chaque langue active. *(calculé)* |
| `official_code` | char |  | Code officiel: Code de la norme suisse (eCH). |
| `sequence` | integer |  | Séquence |


### l10n_ch.gender

Sexe. Module `atrion_master_data, l10n_ch_person`, hérite de `atrion.master.locked.mixin`, `l10n_ch.person.code.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `code` | char | oui | Code: Clé technique ; les interfaces s'y réfèrent pour désigner la valeur. |
| `locked` | boolean |  | Verrouillé: Livré avec atrion et en lecture seule : atrion s'appuie sur ses codes. *(calculé)* |
| `name` | char | oui | Nom |
| `name_translations` | html |  | Traductions: Le nom dans chaque langue active. *(calculé)* |
| `official_code` | char |  | Code officiel: Code de la norme suisse (eCH). |
| `sequence` | integer |  | Séquence |


### l10n_ch.marital.status

État civil. Module `atrion_master_data, l10n_ch_person`, hérite de `atrion.master.locked.mixin`, `l10n_ch.person.code.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `code` | char | oui | Code: Clé technique ; les interfaces s'y réfèrent pour désigner la valeur. |
| `locked` | boolean |  | Verrouillé: Livré avec atrion et en lecture seule : atrion s'appuie sur ses codes. *(calculé)* |
| `name` | char | oui | Nom |
| `name_translations` | html |  | Traductions: Le nom dans chaque langue active. *(calculé)* |
| `official_code` | char |  | Code officiel: Code de la norme suisse (eCH). |
| `sequence` | integer |  | Séquence |


### l10n_ch.residence.permit

Autorisation de séjour. Module `atrion_master_data, l10n_ch_person`, hérite de `atrion.master.locked.mixin`, `l10n_ch.person.code.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `card_letter` | char |  | Lettre de l'autorisation: Lettre du titre de séjour, par exemple B. |
| `code` | char | oui | Code: Clé technique ; les interfaces s'y réfèrent pour désigner la valeur. |
| `locked` | boolean |  | Verrouillé: Livré avec atrion et en lecture seule : atrion s'appuie sur ses codes. *(calculé)* |
| `name` | char | oui | Nom |
| `name_translations` | html |  | Traductions: Le nom dans chaque langue active. *(calculé)* |
| `official_code` | char |  | Code officiel: Code de la norme suisse (eCH). |
| `sequence` | integer |  | Séquence |


### atrion.contact.relation

atrion : relation entre deux contacts. Module `atrion_parties`, hérite de `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `category` | selection |  | Catégorie |
| `contact_id` | → `res.partner` | oui | Contact: Le contact représenté, p. ex. la personne sous curatelle. |
| `correction_note` | text |  | Note de correction |
| `correspondence_to` | selection | oui | Courrier à: Par défaut selon le type ; modifiable par relation. |
| `date_end` | date |  | Jusqu'au: Dernier jour de validité ; vide tant que la période est ouverte. |
| `date_start` | date | oui | Depuis |
| `end_reason_id` | → `atrion.master.relation.end.reason` |  | Motif de fin |
| `is_current` | boolean |  | Actuel: Valable aujourd'hui. *(calculé)* |
| `note` | text |  | Remarque |
| `other_contact_id` | → `res.partner` |  | Personne *(calculé)* |
| `reference` | char |  | Base: P. ex. décision APEA du 12.02.2027, procuration du … |
| `related_contact_id` | → `res.partner` | oui | Représentation: La représentation, p. ex. la curatelle. |
| `relation_type_id` | → `atrion.master.relation.type` | oui | Type |
| `scope` | selection | oui | Étendue: Information seulement : atrion l'affiche avec le bail et ne vérifie aucune signature. |
| `side_label` | char |  | Relation *(calculé)* |


### atrion.merged.contact

atrion : contact fusionné. Module `atrion_parties`, hérite de `atrion.history.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `former_id` | integer |  | Ancien ID de base de données: C'est par lui que le journal d'audit et les appels d'un fournisseur d'IA désignent encore le contact fusionné. |
| `merged_contact_uuid` | char |  | Ancien ID |
| `merged_on` | datetime |  | Fusionné le |
| `name` | char |  | Ancien nom |
| `number` | char |  | Ancien numéro |
| `partner_id` | → `res.partner` | oui | Fusionné dans |


### atrion.quality.check

atrion : contrôle des données. Module `atrion_quality`, hérite de `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `batch_size` | integer |  | Enregistrements par exécution: Pour les contrôles qui interrogent un registre en ligne : après ce nombre d'enregistrements, les constats sont sauvegardés. Le passage continue tant qu'il a le temps, le suivant reprend à partir de là. |
| `category` | selection |  | Catégorie |
| `code` | char | oui | Code |
| `cursor` | integer |  | Dernier enregistrement contrôlé: Où reprend l'exécution suivante, pour les contrôles qui s'exécutent par parties. |
| `description` | text |  | Description |
| `enabled` | boolean |  | Actif: Le contrôle s'exécute en arrière-plan à son intervalle. |
| `interval` | selection | oui | Intervalle |
| `last_checked` | integer |  | Contrôlés lors de la dernière exécution |
| `last_error` | char |  | Erreur de la dernière exécution |
| `last_run_at` | datetime |  | Dernière exécution |
| `name` | char | oui | Nom |
| `next_run_at` | datetime |  | Prochaine exécution |
| `open_count` | integer |  | Constats actifs *(calculé)* |
| `run_requested` | boolean |  | En attente d'exécution: Lancé manuellement depuis la liste : s'exécute en arrière-plan dans les prochaines minutes. |
| `sequence` | integer |  | Séquence |
| `source` | selection |  | Source: Le registre avec lequel le contrôle compare. |


### atrion.quality.finding

atrion : constat d'un contrôle des données. Module `atrion_quality`, hérite de `atrion.chosen.mandates.mixin`, `atrion.public.id.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `atrion_chosen_mandate` | boolean |  | Dans les mandats choisis: Appartient à un mandat coché dans le sélecteur de société ; si aucun n'est coché, chaque enregistrement. *(calculé)* |
| `atrion_uuid` | char |  | ID public: UUID par lequel REST et MCP désignent cet enregistrement ; il ne change jamais. |
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `category` | selection |  | Catégorie |
| `check_id` | → `atrion.quality.check` | oui | Contrôle |
| `company_id` | → `res.company` |  | Entreprise |
| `details` | char |  | Valeur actuelle enregistrée |
| `details_shown` | char |  | Valeur actuelle *(calculé)* |
| `done_at` | datetime |  | Réglé |
| `first_found_at` | datetime |  | Trouvé |
| `last_found_at` | datetime |  | Dernière constatation |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `next_step` | selection |  | Prochaine étape |
| `personal` | boolean |  | Données personnelles protégées |
| `problem` | selection | oui | Problème |
| `record_name` | char |  | Enregistrement |
| `res_id` | many2one_reference | oui | ID de l'enregistrement |
| `res_model` | char | oui | Modèle |
| `state` | selection | oui | Statut |
| `suggestion` | char |  | Proposition enregistrée |
| `suggestion_data` | json |  | Données de la proposition |
| `suggestion_shown` | char |  | Proposition *(calculé)* |
| `translations` | json |  | Textes dans chaque langue |
| `without_egid` | boolean |  | Bâtiment sans EGID *(calculé)* |


### atrion.setting.value

atrion : valeur d’un paramètre pour un mandat. Module `atrion_settings`, hérite de `atrion.history.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `audit_history_html` | html |  | Historique: Les modifications et événements de cet enregistrement tels que l'audit les a enregistrés ; ils apparaissent environ une minute plus tard. *(calculé)* |
| `mandate_id` | → `atrion.mandate` | oui | Mandat |
| `setting_id` | → `atrion.setting` | oui | Paramètre |
| `stored_value` | char | oui | Valeur enregistrée |
| `value_display` | char |  | Valeur *(calculé)* |


### l10n_ch.gwr.cache

Suisse : réponse du RegBL conservée un jour. Module `l10n_ch_gwr`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `fetched_at` | datetime | oui | Récupéré le |
| `key` | char | oui | Clé |
| `payload` | text | oui | Contenu |


### l10n_ch.post.house

Numéro de maison de La Poste. Module `l10n_ch_locality`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `building_names` | text |  | Noms de bâtiments: Un par ligne. |
| `hauskey` | integer | oui | Clé de maison |
| `missing_since` | date |  | Manque depuis: Si l'entrée manque aussi dans le fichier suivant, elle est supprimée. |
| `number` | char |  | Numéro: Avec son complément, p. ex. 12a ; vide si la rue n'en a pas. |
| `official` | boolean |  | Officiel: Numéro de la mensuration officielle. |
| `street_id` | → `l10n_ch.post.street` | oui | Rue |


### l10n_ch.post.postcode

NPA de La Poste. Module `l10n_ch_locality`, hérite de `l10n_ch.label.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `additional_number` | char |  | Chiffre complémentaire |
| `bfs_number` | integer |  | Numéro OFS |
| `canton` | char |  | Canton |
| `language` | selection |  | Langue |
| `name` | char | oui | Nom |
| `onrp` | integer | oui | ONRP: Clé du NPA chez La Poste. |
| `other_names` | text |  | Autres noms: Un par ligne. |
| `run_id` | → `l10n_ch.locality.run` |  | Dernière mise à jour |
| `short_name` | char |  | Nom abrégé: 18 caractères. |
| `valid_from` | date |  | Valable dès |
| `valid_to` | date |  | Valable jusqu'au |
| `zip` | char | oui | NPA |
| `zip_type` | selection | oui | Type de NPA |


### l10n_ch.post.street

Rue ou nom de bâtiment de La Poste. Module `l10n_ch_locality`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `canton` | char |  | Canton *(calculé)* |
| `house_count` | integer |  | Nombre de numéros de maison *(calculé)* |
| `house_ids` | ⇇ `l10n_ch.post.house` |  | Numéros de maison |
| `kind` | selection | oui | Type |
| `locality` | char |  | Localité *(calculé)* |
| `missing_since` | date |  | Manque depuis: Si l'entrée manque aussi dans le fichier suivant, elle est supprimée. |
| `name` | char | oui | Nom |
| `official` | boolean |  | Officiel: Nom de la mensuration officielle. |
| `other_names` | text |  | Autres noms: Un par ligne. |
| `postcode_id` | → `l10n_ch.post.postcode` | oui | NPA de La Poste |
| `short_name` | char |  | Nom abrégé |
| `strid` | integer | oui | STRID: Clé de la rue auprès de la Poste. |
| `zip` | char | oui | NPA |


### l10n_ch.postcode

NPA suisse. Module `l10n_ch_locality`, hérite de `l10n_ch.label.mixin`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `additional_number` | char |  | Chiffre complémentaire |
| `canton` | char |  | Abréviation du canton |
| `city_id` | → `res.city` |  | Localité |
| `coord_e` | float |  | Est (MN95) *(calculé)* |
| `coord_n` | float |  | Nord (MN95) *(calculé)* |
| `country_id` | → `res.country` |  | Pays |
| `language` | selection |  | Langue |
| `municipality_id` | → `l10n_ch.municipality` |  | Commune *(calculé)* |
| `municipality_ids` | ⇄ `l10n_ch.municipality` |  | Toutes les communes: Toutes les communes sur lesquelles s'étend la localité. *(calculé)* |
| `name` | char |  | Nom |
| `post_postcode_id` | → `l10n_ch.post.postcode` |  | NPA de La Poste |
| `source` | selection |  | Source |
| `state_id` | → `res.country.state` |  | Canton |
| `valid_from` | date |  | Valable dès |
| `valid_to` | date |  | Valable jusqu'au |
| `zip` | char |  | NPA |
| `zip_type` | selection |  | Type de NPA |


### l10n_ch.price.index

Indice suisse des prix à la consommation. Module `l10n_ch_rent_index`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `base_month` | date | oui | Base de l'indice: Le mois dont l'indice est de 100 points. |
| `manual` | boolean |  | Saisie manuelle |
| `month` | date | oui | Mois |
| `published_on` | date |  | Publié le: Sans jour, la valeur est considérée comme publiée dès le deuxième mois après le sien. |
| `run_id` | → `l10n_ch.price.index.run` |  | Dernière mise à jour |
| `value` | float | oui | Indice |


### l10n_ch.price.index.run

Mise à jour de l'indice suisse des prix à la consommation. Module `l10n_ch_rent_index`, hérite de `l10n_ch.register.run`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `count_archived` | integer |  | Plus valable |
| `count_created` | integer |  | Nouveaux |
| `count_kept` | integer |  | Saisies manuelles conservées |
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
| `source_url` | char |  | Source |
| `started_at` | datetime | oui | Démarrée |
| `state` | selection | oui | Statut |
| `trigger` | selection | oui | Déclencheur |
| `unchanged_file` | boolean |  | Même fichier que la dernière fois |
| `user_id` | → `res.users` |  | Démarrée par |


### l10n_ch.reference.rate

Taux d'intérêt de référence suisse. Module `l10n_ch_rent_index`, hérite de `mail.activity.mixin`, `mail.thread`.

| Champ | Type | Obligatoire | Signification |
|---|---|---|---|
| `active` | boolean |  | Actif |
| `checked_on` | date | oui | Dernière confirmation le: Le jour où ce taux a été comparé pour la dernière fois avec la publication de l'Office fédéral du logement. |
| `rate` | float | oui | Taux (%) |
| `source_url` | char |  | Source |
| `valid_from` | date | oui | Valable dès |
