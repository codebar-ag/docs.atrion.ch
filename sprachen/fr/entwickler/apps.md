---
description: "Tous les modules d'atrion avec nom technique, dépendances et la page qui les décrit."
---

# Apps

Tous les modules d'atrion issus de [core.atrion.ch](https://github.com/codebar-ag/core.atrion.ch), dans l'ordre d'installation. La page de chaque app se trouve dans son domaine. Les clients installent `atrion` ; il apporte les six modules de domaine `atrion_base` à `atrion_quality`, chacun dépendant du précédent.

| Module | App | Dépend de | Décrit sous |
|---|---|---|---|
| `atrion_precheck` | Contrôle préalable atrion | `base`, `web` | [Installation](../installation/atrion_precheck.md) |
| `audit_trail` | Audit | `base`, `web`, `mail` | [Administration › Audit](../benutzer/administration/audit/audit_trail.md) |
| `partner_company_manual` | Entreprise ou personne | `base` | [Contacts et parties](../benutzer/verwaltung/kontakte-und-parteien/partner_company_manual.md) |
| `l10n_ch_person` | Données personnelles suisses | `contacts` | [Contacts et parties](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_person.md) |
| `l10n_ch_company` | Données d'entreprise suisses | `contacts` | [Contacts et parties](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_company.md) |
| `l10n_ch_address` | Adresses suisses | `contacts`, `base_address_extended` | [Contacts et parties](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_address.md) |
| `l10n_ch_locality` | Localités et communes | `base_address_extended`, `base_setup` | [Données de base](../benutzer/stammdaten/l10n_ch_locality.md) |
| `l10n_ch_bank_master` | Répertoire des banques | `base_setup` | [Données de base](../benutzer/stammdaten/l10n_ch_bank_master.md) |
| `l10n_ch_rent_index` | Indices des loyers | `base_setup`, `mail`, `l10n_ch_register` | [Données de base](../benutzer/stammdaten/l10n_ch_rent_index.md) |
| `l10n_ch_zefix` | Entreprises de ZEFIX | `base_setup`, `l10n_ch_company`, `l10n_ch_register` | [Qualité des données](../benutzer/datenqualitaet/index.md) (proposition d'IDE) |
| `l10n_ch_gwr` | Bâtiments et logements du RegBL | `base` | [Parc immobilier › RegBL](../benutzer/verwaltung/bestand/index.md#regbl) |
| `atrion_base` | Gérance (base), Autorisations | `mail`, `l10n_ch`, `audit_trail`, `atrion_precheck`, `l10n_ch_person` | [Autorisations](../benutzer/administration/berechtigungen/index.md), [Gérances](../benutzer/verwaltung/organisation/verwaltungen.md) |
| `atrion_master_data` | Données de base | `atrion_base`, `contacts`, `l10n_ch_company`, `l10n_ch_address`, `l10n_ch_locality`, `l10n_ch_bank_master`, `l10n_ch_rent_index`, `l10n_ch_zefix` | [Données de base](../benutzer/stammdaten/stammdaten-uebersicht.md) |
| `atrion_parties` | Contacts et parties | `atrion_master_data`, `phone_validation`, `base_address_extended`, `partner_company_manual` | [Contacts et parties](../benutzer/verwaltung/kontakte-und-parteien/index.md) |
| `atrion_mandates` | Mandats | `atrion_parties` | [Mandats](../benutzer/verwaltung/mandate/index.md) |
| `atrion_properties` | Parc immobilier | `atrion_mandates`, `analytic`, `l10n_ch_gwr` | [Parc immobilier](../benutzer/verwaltung/bestand/index.md), [Vue d'ensemble](../benutzer/verwaltung/uebersicht.md) |
| `atrion_quality` | Qualité des données | `atrion_properties` | [Qualité des données](../benutzer/datenqualitaet/index.md) |
| `atrion` | atrion (installe les six modules de domaine) | `atrion_base`, `atrion_master_data`, `atrion_parties`, `atrion_mandates`, `atrion_properties`, `atrion_quality` | [atrion](../benutzer/verwaltung/atrion.md) |
| `atrion_api` | API et MCP (deux apps) | `atrion` | [API](../api/atrion_api.md) |
| `atrion_ai` | AI | `atrion`, `atrion_api` | [Administration › AI](../benutzer/administration/ki/atrion_ai.md) |
| `atrion_kai` | Kai | `atrion_ai` | [Kai](../benutzer/kai/atrion_kai.md) |
| `atrion_documents` | Documents | `atrion_properties`, `documents`, `report_weasyprint` | [Documents](../benutzer/verwaltung/dokumente/atrion_documents.md) |
| `atrion_inbox` | Entrée | `atrion_documents`, `atrion_ai` | [Entrée](../benutzer/verwaltung/eingang/atrion_inbox.md) |
| `report_weasyprint` | WeasyPrint : PDF | `web` | Crée les PDF au format d’archivage ; pas de fonctions propres |
| `atrion_feedback` | atrion Feedback | `web`, `base_setup` | [Collaborer](../benutzer/im-alltag/zusammenarbeiten/atrion_feedback.md) |
| `atrion_theme` | atrion Theme | `web`, `web_enterprise`, `auth_totp` | Couleurs, police et favicon de l'interface ; aucune fonction propre |
| `atrion_mail` | atrion Mail (s'installe automatiquement) | `mail`, `auth_signup`, `auth_totp_mail` | Textes des e-mails aux utilisateurs (invitation, double authentification, code de connexion) ; aucune fonction propre |
| `atrion_du` | atrion Du (s'installe automatiquement) | `base`, `web`, `mail`, `contacts`, `auth_signup`, `auth_totp` et d'autres | Les textes allemands d'Odoo à la forme «du» ; aucune fonction propre |

Comment les modules s'articulent est décrit sous [atrion et Odoo](aufbau.md), leurs modèles sous [Modèle de données](datenmodell.md).
