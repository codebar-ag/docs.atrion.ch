---
description: "All modules of atrion with technical name, dependencies and the page on which they are described."
---

# Apps

All modules of atrion from [core.atrion.ch](https://github.com/codebar-ag/core.atrion.ch), in installation order. The page of every app is in its area.

| Module | App | Depends on | Described under |
|---|---|---|---|
| `atrion_precheck` | atrion Pre-check | `base`, `web` | [Installation](../installation/atrion_precheck.md) |
| `audit_trail` | Audit | `base`, `web`, `mail` | [Administration › Audit](../benutzer/administration/audit/audit_trail.md) |
| `partner_company_manual` | Company or Person | `base` | [Contacts and parties](../benutzer/verwaltung/kontakte-und-parteien/partner_company_manual.md) |
| `l10n_ch_person` | Swiss personal data | `contacts` | [Contacts and parties](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_person.md) |
| `l10n_ch_company` | Swiss company data | `contacts` | [Contacts and parties](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_company.md) |
| `l10n_ch_address` | Swiss addresses | `contacts`, `base_address_extended` | [Contacts and parties](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_address.md) |
| `l10n_ch_locality` | Localities and municipalities | `base_address_extended`, `base_setup` | [Master data](../benutzer/stammdaten/l10n_ch_locality.md) |
| `l10n_ch_bank_master` | Bank master | `base_setup` | [Master data](../benutzer/stammdaten/l10n_ch_bank_master.md) |
| `atrion` | atrion | `mail`, `contacts`, `base_address_extended`, `phone_validation`, `l10n_ch`, `audit_trail`, `atrion_precheck`, `partner_company_manual`, `l10n_ch_person`, `l10n_ch_company`, `l10n_ch_address`, `l10n_ch_locality`, `l10n_ch_bank_master` | [Mandates, parties and contacts](../benutzer/verwaltung/atrion.md) |
| `atrion_permissions` | Permissions | `atrion` | [Administration › Permissions](../benutzer/administration/berechtigungen/atrion_permissions.md) |
| `atrion_api` | API and MCP (two apps) | `atrion` | [API](../api/atrion_api.md) |
| `atrion_feedback` | atrion Feedback | `web`, `base_setup` | [Working together](../benutzer/im-alltag/zusammenarbeiten/atrion_feedback.md) |
| `atrion_theme` | atrion Theme | `web`, `web_enterprise` | Colours, font and favicon of the interface; no functions of its own |

How the modules fit together is described under [atrion and Odoo](aufbau.md), their models under [Data model](datenmodell.md).
