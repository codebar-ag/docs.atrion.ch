---
description: "Outils MCP d'atrion pour Données de base : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Données de base

Les listes de sélection. Les listes verrouillées ne sont disponibles qu'en lecture via REST. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `bank_read` | lecture | atrion User | Lit une banque du répertoire des banques par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/bank_read.md)) |
| `bank_search` | lecture | atrion User | Recherche les banques du répertoire des banques par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/bank_search.md)) |
| `document_type_read` | lecture | atrion User | Lit un type de document par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/document_type_read.md)) |
| `document_type_search` | lecture | atrion User | Recherche les types de documents par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/document_type_search.md)) |
| `house_knowledge_archive` | écriture | atrion Administrator | Archive un texte des règles internes. ([REST](../../api/referenz/stammdaten/house_knowledge_archive.md)) |
| `house_knowledge_create` | écriture | atrion Administrator | Crée un texte des règles internes. ([REST](../../api/referenz/stammdaten/house_knowledge_create.md)) |
| `house_knowledge_delete_mistake` | écriture | atrion Administrator | Supprime définitivement un texte des règles internes saisi par erreur : rien n'y renvoie ; les réponses déjà données gardent leur courte citation. ([REST](../../api/referenz/stammdaten/house_knowledge_delete_mistake.md)) |
| `house_knowledge_read` | lecture | atrion Administrator | Lit un texte des règles internes par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/house_knowledge_read.md)) |
| `house_knowledge_search` | lecture | atrion Administrator | Recherche les textes des règles internes par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/house_knowledge_search.md)) |
| `house_knowledge_update` | écriture | atrion Administrator | Modifie des champs du texte des règles internes. ([REST](../../api/referenz/stammdaten/house_knowledge_update.md)) |
| `inbox_configure` | écriture | base.group_system | Modifie l'adresse e-mail de l'entrée et de qui elle accepte les e-mails. ([REST](../../api/referenz/stammdaten/inbox_configure.md)) |
| `inbox_settings` | lecture | base.group_system | Affiche l'adresse e-mail de l'entrée et de qui elle accepte les e-mails. ([REST](../../api/referenz/stammdaten/inbox_settings.md)) |
| `mandate_bank_account_confirm` | écriture | account.group_validate_bank_account | Confirme comme authentique un compte d'un mandat, afin qu'Odoo comptabilise des factures avec ce compte : comparez d'abord l'IBAN avec un document de la banque et indiquez celui que vous avez comparé. ([REST](../../api/referenz/stammdaten/mandate_bank_account_confirm.md)) |
| `mandate_bank_account_read` | lecture | atrion User | Lit un compte bancaire d'un mandat par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/mandate_bank_account_read.md)) |
| `mandate_bank_account_search` | lecture | atrion User | Recherche les comptes bancaires des mandats par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/mandate_bank_account_search.md)) |
| `address_check` | lecture | atrion User | Vérifie des adresses dans le répertoire des rues de la Poste : NPA, rue et numéro, en tolérant les abréviations (Str., St.), les accents et les petites fautes de frappe, avec l'orthographe de la Poste. ([REST](../../api/referenz/stammdaten/address_check.md)) |
| `bank_lookup_iban` | lecture | atrion User | Trouve la banque d'un IBAN suisse ou liechtensteinois dans le répertoire des banques de SIX : l'entrée de son IID, la banque dont les données s'appliquent (la successeure d'une banque fusionnée, la titulaire d'un QR-IID) et un avis pour les QR-IBAN et les banques fusionnées, non valables ou inconnues. ([REST](../../api/referenz/stammdaten/bank_lookup_iban.md)) |
| `master_data_lists` | lecture | atrion User | Renvoie toutes les listes de données de base d'atrion en une fois : par liste, ses valeurs avec id, code, libellés en allemand, français, italien et anglais, position et indicateur actif. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `rent_index_lookup` | lecture | atrion User | Les deux chiffres sur lesquels repose un loyer en Suisse, pour un jour : le taux d'intérêt de référence en vigueur et le dernier indice des prix à la consommation publié. ([REST](../../api/referenz/stammdaten/rent_index_lookup.md)) |
| `zefix_lookup` | lecture | atrion User | Les détails d'une entrée ZEFIX par son IDE, avec l'adresse du siège et, pour une entreprise reprise, celles qui lui succèdent. ([REST](../../api/referenz/stammdaten/zefix_lookup.md)) |
| `zefix_search` | lecture | atrion User | Recherche dans ZEFIX, l'index central des raisons de commerce des registres du commerce suisses, par nom ou IDE. ([REST](../../api/referenz/stammdaten/zefix_search.md)) |
| `master_industry_archive` | écriture | atrion Administrator | Archive une branche ou profession. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | écriture | atrion Administrator | Crée une branche ou profession. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lecture | atrion User | Lit une branche ou profession par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lecture | atrion User | Recherche les branches et professions par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | écriture | atrion Administrator | Modifie des champs de la branche ou profession. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
| `master_team_role_archive` | écriture | atrion Administrator | Archive un rôle dans une équipe. ([REST](../../api/referenz/stammdaten/master_team_role_archive.md)) |
| `master_team_role_create` | écriture | atrion Administrator | Crée un rôle dans une équipe. ([REST](../../api/referenz/stammdaten/master_team_role_create.md)) |
| `master_team_role_read` | lecture | atrion User | Lit un rôle dans une équipe par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/master_team_role_read.md)) |
| `master_team_role_search` | lecture | atrion User | Recherche les rôles dans une équipe par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/master_team_role_search.md)) |
| `master_team_role_update` | écriture | atrion Administrator | Modifie des champs d'un rôle dans une équipe. ([REST](../../api/referenz/stammdaten/master_team_role_update.md)) |
| `municipality_read` | lecture | atrion User | Lit une commune par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/municipality_read.md)) |
| `municipality_search` | lecture | atrion User | Recherche les communes par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/municipality_search.md)) |
| `postal_code_read` | lecture | atrion User | Lit un numéro postal par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/postal_code_read.md)) |
| `postal_code_search` | lecture | atrion User | Recherche les numéros postaux par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/postal_code_search.md)) |
| `street_read` | lecture | atrion User | Lit une rue de la Poste par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/street_read.md)) |
| `street_search` | lecture | atrion User | Recherche des rues par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/street_search.md)) |
