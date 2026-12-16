---
description: "Référence de l'API atrion : Données de base. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Données de base

Les listes de sélection. Les listes verrouillées ne sont disponibles qu'en lecture via REST.

<div class="atrion-karten" markdown>
[**bank_search** `GET /banks` Recherche les banques du répertoire des banques par filtre, texte libre et tri.](bank_search.md)
[**bank_read** `GET /banks/{id}` Lit une banque du répertoire des banques par son id, avec tous les champs que l'API affiche.](bank_read.md)
[**master_address_type_search** `GET /master_address_types` Recherche les types d'adresse par filtre, texte libre et tri.](master_address_type_search.md)
[**master_address_type_read** `GET /master_address_types/{id}` Lit un type d'adresse par son id, avec tous les champs que l'API affiche.](master_address_type_read.md)
[**master_bank_usage_search** `GET /master_bank_usages` Recherche les usages de compte bancaire par filtre, texte libre et tri.](master_bank_usage_search.md)
[**master_bank_usage_read** `GET /master_bank_usages/{id}` Lit un usage de compte bancaire par son id, avec tous les champs que l'API affiche.](master_bank_usage_read.md)
[**master_communication_type_search** `GET /master_communication_types` Recherche les types de communication par filtre, texte libre et tri.](master_communication_type_search.md)
[**master_communication_type_read** `GET /master_communication_types/{id}` Lit un type de communication par son id, avec tous les champs que l'API affiche.](master_communication_type_read.md)
[**master_community_type_search** `GET /master_community_types` Recherche les types de communauté par filtre, texte libre et tri.](master_community_type_search.md)
[**master_community_type_read** `GET /master_community_types/{id}` Lit un type de communauté par son id, avec tous les champs que l'API affiche.](master_community_type_read.md)
[**bank_lookup_iban** `POST /op/bank.lookup_iban` Trouve la banque d'un IBAN suisse ou liechtensteinois dans le répertoire des banques de SIX : l'entrée de son IID, la banque dont les données s'appliquent (la successeure d'une banque fusionnée, la titulaire d'un QR-IID) et un avis pour les QR-IBAN et les banques fusionnées, non valables ou inconnues.](bank_lookup_iban.md)
[**master_data_lists** `POST /op/master_data.lists` Renvoie toutes les listes de données de base d'atrion en une fois : par liste, ses valeurs avec id, code, libellés en allemand, français, italien et anglais, position et indicateur actif.](master_data_lists.md)
[**zefix_lookup** `POST /op/zefix.lookup` Les détails d'une entrée ZEFIX par son IDE, avec l'adresse du siège.](zefix_lookup.md)
[**zefix_search** `POST /op/zefix.search` Recherche dans ZEFIX, l'index central des raisons de commerce des registres du commerce suisses, par nom ou IDE.](zefix_search.md)
[**master_gender_search** `GET /master_genders` Recherche les sexes par filtre, texte libre et tri.](master_gender_search.md)
[**master_gender_read** `GET /master_genders/{id}` Lit un sexe par son id, avec tous les champs que l'API affiche.](master_gender_read.md)
[**master_industry_search** `GET /master_industries` Recherche les branches et professions par filtre, texte libre et tri.](master_industry_search.md)
[**master_industry_create** `POST /master_industries` Crée une branche ou profession.](master_industry_create.md)
[**master_industry_read** `GET /master_industries/{id}` Lit une branche ou profession par son id, avec tous les champs que l'API affiche.](master_industry_read.md)
[**master_industry_update** `PATCH /master_industries/{id}` Modifie des champs de la branche ou profession.](master_industry_update.md)
[**master_industry_archive** `POST /master_industries/{id}/archive` Archive une branche ou profession.](master_industry_archive.md)
[**master_legal_form_search** `GET /master_legal_forms` Recherche les formes juridiques par filtre, texte libre et tri.](master_legal_form_search.md)
[**master_legal_form_read** `GET /master_legal_forms/{id}` Lit une forme juridique par son id, avec tous les champs que l'API affiche.](master_legal_form_read.md)
[**master_management_scope_search** `GET /master_management_scopes` Recherche les types de gérance par filtre, texte libre et tri.](master_management_scope_search.md)
[**master_management_scope_read** `GET /master_management_scopes/{id}` Lit un type de gérance par son id, avec tous les champs que l'API affiche.](master_management_scope_read.md)
[**master_mandate_state_search** `GET /master_mandate_states` Recherche les statuts de mandat par filtre, texte libre et tri.](master_mandate_state_search.md)
[**master_mandate_state_read** `GET /master_mandate_states/{id}` Lit un statut de mandat par son id, avec tous les champs que l'API affiche.](master_mandate_state_read.md)
[**master_mandate_type_search** `GET /master_mandate_types` Recherche les types de mandat par filtre, texte libre et tri.](master_mandate_type_search.md)
[**master_mandate_type_read** `GET /master_mandate_types/{id}` Lit un type de mandat par son id, avec tous les champs que l'API affiche.](master_mandate_type_read.md)
[**master_marital_status_search** `GET /master_marital_statuses` Recherche les états civils par filtre, texte libre et tri.](master_marital_status_search.md)
[**master_marital_status_read** `GET /master_marital_statuses/{id}` Lit un état civil par son id, avec tous les champs que l'API affiche.](master_marital_status_read.md)
[**master_membership_end_reason_search** `GET /master_membership_end_reasons` Recherche les motifs de fin d'affiliation par filtre, texte libre et tri.](master_membership_end_reason_search.md)
[**master_membership_end_reason_read** `GET /master_membership_end_reasons/{id}` Lit un motif de fin d'affiliation par son id, avec tous les champs que l'API affiche.](master_membership_end_reason_read.md)
[**master_membership_role_search** `GET /master_membership_roles` Recherche les rôles dans les parties par filtre, texte libre et tri.](master_membership_role_search.md)
[**master_membership_role_read** `GET /master_membership_roles/{id}` Lit un rôle dans la partie par son id, avec tous les champs que l'API affiche.](master_membership_role_read.md)
[**master_notification_channel_search** `GET /master_notification_channels` Recherche les canaux de notification par filtre, texte libre et tri.](master_notification_channel_search.md)
[**master_notification_channel_read** `GET /master_notification_channels/{id}` Lit un canal de notification par son id, avec tous les champs que l'API affiche.](master_notification_channel_read.md)
[**master_party_type_search** `GET /master_party_types` Recherche les types de partie par filtre, texte libre et tri.](master_party_type_search.md)
[**master_party_type_read** `GET /master_party_types/{id}` Lit un type de partie par son id, avec tous les champs que l'API affiche.](master_party_type_read.md)
[**master_residence_permit_search** `GET /master_residence_permits` Recherche les autorisations de séjour par filtre, texte libre et tri.](master_residence_permit_search.md)
[**master_residence_permit_read** `GET /master_residence_permits/{id}` Lit une autorisation de séjour par son id, avec tous les champs que l'API affiche.](master_residence_permit_read.md)
[**master_termination_reason_search** `GET /master_termination_reasons` Recherche les motifs de résiliation par filtre, texte libre et tri.](master_termination_reason_search.md)
[**master_termination_reason_read** `GET /master_termination_reasons/{id}` Lit un motif de résiliation par son id, avec tous les champs que l'API affiche.](master_termination_reason_read.md)
[**municipality_search** `GET /municipalities` Recherche les communes par filtre, texte libre et tri.](municipality_search.md)
[**municipality_read** `GET /municipalities/{id}` Lit une commune par son id, avec tous les champs que l'API affiche.](municipality_read.md)
[**postal_code_search** `GET /postal_codes` Recherche les numéros postaux par filtre, texte libre et tri.](postal_code_search.md)
[**postal_code_read** `GET /postal_codes/{id}` Lit un numéro postal par son id, avec tous les champs que l'API affiche.](postal_code_read.md)
</div>
