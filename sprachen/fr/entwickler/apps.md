---
description: "Tous les modules d'atrion avec nom technique, dépendances et la page qui les décrit."
---

# Apps

Tous les modules d'atrion issus de [core.atrion.ch](https://github.com/codebar-ag/core.atrion.ch), dans l'ordre d'installation. La page de chaque app se trouve dans son domaine.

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
| `atrion` | atrion | `mail`, `contacts`, `base_address_extended`, `phone_validation`, `l10n_ch`, `audit_trail`, `atrion_precheck`, `partner_company_manual`, `l10n_ch_person`, `l10n_ch_company`, `l10n_ch_address`, `l10n_ch_locality`, `l10n_ch_bank_master` | [Mandats, parties et contacts](../benutzer/verwaltung/atrion.md) |
| `atrion_permissions` | Autorisations | `atrion` | [Administration › Autorisations](../benutzer/administration/berechtigungen/atrion_permissions.md) |
| `atrion_api` | API et MCP (deux apps) | `atrion` | [API](../api/atrion_api.md) |
| `atrion_feedback` | atrion Feedback | `web`, `base_setup` | [Collaborer](../benutzer/im-alltag/zusammenarbeiten/atrion_feedback.md) |
| `atrion_theme` | atrion Theme | `web`, `web_enterprise` | Couleurs, police et favicon de l'interface ; aucune fonction propre |

Comment les modules s'articulent est décrit sous [atrion et Odoo](aufbau.md), leurs modèles sous [Modèle de données](datenmodell.md).
