---
description: "Tous les modules d'atrion avec nom technique, dépendances et la page qui les décrit."
---

# Apps

Tous les modules d'atrion issus de [core.atrion.ch](https://github.com/codebar-ag/core.atrion.ch), dans l'ordre d'installation. La page de chaque app se trouve dans son domaine. Une instance installe `atrion` avec ses modules de domaine, puis les autres apps ; `odoo atrion_setup --install` fait les deux. Les dépendances du tableau proviennent du code.

| Module | App | Dépend de | Décrit sous |
|---|---|---|---|
| `atrion_precheck` | Contrôle préalable atrion | `base`, `web` | [Installation](../installation/atrion_precheck.md) |
| `audit_trail` | Audit | `base`, `mail`, `web` | [Administration › Audit](../benutzer/administration/audit/audit_trail.md) |
| `partner_company_manual` | Entreprise ou personne | `base` | [Contacts et parties](../benutzer/verwaltung/kontakte-und-parteien/partner_company_manual.md) |
| `l10n_ch_person` | Données personnelles suisses | `contacts` | [Contacts et parties](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_person.md) |
| `l10n_ch_company` | Données d'entreprise suisses | `contacts` | [Contacts et parties](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_company.md) |
| `l10n_ch_address` | Adresses suisses | `base_address_extended`, `contacts` | [Contacts et parties](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_address.md) |
| `l10n_ch_locality` | Localités et communes | `base_address_extended`, `base_setup`, `l10n_ch_register` | [Données de base](../benutzer/stammdaten/l10n_ch_locality.md) |
| `l10n_ch_bank_master` | Répertoire des banques | `base_setup`, `l10n_ch_register` | [Données de base](../benutzer/stammdaten/l10n_ch_bank_master.md) |
| `l10n_ch_register` | Registres suisses | `base` | Base commune des registres : récupération et exécutions ; pas de fonctions propres |
| `l10n_ch_rent_index` | Indices des loyers | `base_setup`, `l10n_ch_register`, `mail` | [Données de base](../benutzer/stammdaten/l10n_ch_rent_index.md) |
| `l10n_ch_zefix` | Entreprises de ZEFIX | `base_setup`, `l10n_ch_company`, `l10n_ch_register` | [Qualité des données](../benutzer/datenqualitaet/index.md) (proposition d'IDE) |
| `l10n_ch_gwr` | Bâtiments et logements du RegBL | `l10n_ch_register` | [Parc immobilier › RegBL](../benutzer/verwaltung/bestand/index.md#regbl) |
| `atrion_base` | Gérance (base), Autorisations | `atrion_precheck`, `audit_trail`, `l10n_ch`, `l10n_ch_person`, `mail`, `rpc`, `web_enterprise` | [Autorisations](../benutzer/administration/berechtigungen/index.md), [Gérances](../benutzer/verwaltung/organisation/verwaltungen.md) |
| `atrion_settings` | Paramètres | `atrion_base` | [Paramètres](../benutzer/verwaltung/atrion_settings.md) |
| `atrion_master_data` | Données de base | `atrion_settings`, `contacts`, `l10n_ch_address`, `l10n_ch_bank_master`, `l10n_ch_company`, `l10n_ch_locality`, `l10n_ch_rent_index`, `l10n_ch_zefix` | [Données de base](../benutzer/stammdaten/stammdaten-uebersicht.md) |
| `atrion_parties` | Contacts et parties | `atrion_master_data`, `base_address_extended`, `partner_company_manual`, `phone_validation` | [Contacts et parties](../benutzer/verwaltung/kontakte-und-parteien/index.md) |
| `atrion_mandates` | Mandats | `atrion_parties` | [Mandats](../benutzer/verwaltung/mandate/index.md) |
| `atrion_properties` | Parc immobilier | `analytic`, `atrion_mandates`, `l10n_ch_gwr` | [Parc immobilier](../benutzer/verwaltung/bestand/index.md), [Vue d'ensemble](../benutzer/verwaltung/uebersicht.md) |
| `atrion_contracts` | Baux | `atrion_properties` | [Baux](../benutzer/verwaltung/mietvertraege/atrion_contracts.md) |
| `atrion_quality` | Qualité des données | `atrion_contracts` | [Qualité des données](../benutzer/datenqualitaet/index.md) |
| `atrion` | atrion (installe les modules de domaine) | `atrion_accounting`, `atrion_base`, `atrion_contracts`, `atrion_mandates`, `atrion_master_data`, `atrion_parties`, `atrion_properties`, `atrion_quality`, `atrion_receivables`, `atrion_settings` | [atrion](../benutzer/verwaltung/atrion.md) |
| `atrion_accounting` | atrion Comptabilité | `account_bank_statement_extract`, `account_invoice_extract`, `account_iso20022`, `accountant`, `atrion_mandates`, `l10n_ch_reports` | Assujettissement à la TVA et période de décompte du mandat ; pas de fonctions propres |
| `atrion_receivables` | Créances | `atrion_accounting`, `atrion_contracts` | [Comptabilité](../benutzer/verwaltung/buchhaltung/atrion_receivables.md) |
| `atrion_api` | API et MCP (deux apps) | `atrion` | [API](../api/atrion_api.md) |
| `atrion_ai` | IA | `atrion`, `atrion_api`, `report_weasyprint` | [Administration › IA](../benutzer/administration/ki/atrion_ai.md) |
| `atrion_kai` | Kai | `atrion_ai` | [Kai](../benutzer/kai/atrion_kai.md) |
| `atrion_documents` | Documents | `atrion_contracts`, `documents`, `report_weasyprint` | [Documents](../benutzer/verwaltung/dokumente/atrion_documents.md) |
| `atrion_inbox` | Entrée | `atrion_ai`, `atrion_contracts`, `atrion_documents` | [Entrée](../benutzer/verwaltung/eingang/atrion_inbox.md) |
| `atrion_lease_forms` | Formules pour le loyer initial | `atrion_documents` | [Baux](../benutzer/verwaltung/mietvertraege/atrion_lease_forms.md) |
| `atrion_privacy` | Protection des données | `atrion_ai`, `atrion_api`, `atrion_contracts`, `atrion_documents` | [Administration › Protection des données](../benutzer/administration/datenschutz/atrion_privacy.md) |
| `report_weasyprint` | WeasyPrint : PDF | `web` | Crée les PDF au format d’archivage ; pas de fonctions propres |
| `feedback_widget` | Feedback | `base_setup`, `web` | [Collaborer](../benutzer/im-alltag/zusammenarbeiten/feedback_widget.md) |
| `atrion_theme` | atrion Theme | `auth_totp`, `web`, `web_enterprise` | Couleurs, police et favicon de l'interface ; aucune fonction propre |
| `atrion_mail` | atrion Mail (s'installe automatiquement) | `auth_signup`, `auth_totp_mail`, `mail` | Textes des e-mails aux utilisateurs (invitation, double authentification, code de connexion) ; aucune fonction propre |
| `atrion_du` | atrion Du (s'installe automatiquement) | `auth_signup`, `auth_totp`, `base`, `base_import`, `base_setup`, `bus`, `contacts`, `html_editor`, `mail`, `web`, `web_tour` | Les textes allemands d'Odoo à la forme «du» ; aucune fonction propre |
| `atrion_setup` | atrion Setup | `atrion`, `atrion_ai`, `atrion_api`, `atrion_precheck`, `auth_password_policy`, `auth_totp_mail` | Commande `odoo atrion_setup`, configure une instance à partir de variables d'environnement ; pas d'interface |
| `azure_application_insights` | Azure Application Insights | `base` | Signale erreurs et durées à Azure Application Insights si le serveur l'active ; atrion ne l'installe pas |

Comment les modules s'articulent est décrit sous [atrion et Odoo](aufbau.md), leurs modèles sous [Modèle de données](datenmodell.md).
