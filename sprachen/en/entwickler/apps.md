---
description: "All modules of atrion with technical name, dependencies and the page on which they are described."
---

# Apps

All modules of atrion from [core.atrion.ch](https://github.com/codebar-ag/core.atrion.ch), in installation order. The page of every app is in its area. Customers install `atrion`; it brings the six area modules `atrion_base` to `atrion_quality`, each depending on the one before.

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
| `l10n_ch_rent_index` | Rent indexes | `base_setup`, `mail`, `l10n_ch_register` | [Master data](../benutzer/stammdaten/l10n_ch_rent_index.md) |
| `l10n_ch_zefix` | Companies from ZEFIX | `base_setup`, `l10n_ch_company`, `l10n_ch_register` | [Data Checks](../benutzer/datenqualitaet/index.md) (UID proposal) |
| `l10n_ch_gwr` | Buildings and dwellings from the GWR | `base` | [Portfolio › GWR](../benutzer/verwaltung/bestand/index.md#gwr) |
| `atrion_base` | Management (foundation), Permissions | `mail`, `l10n_ch`, `audit_trail`, `atrion_precheck`, `l10n_ch_person` | [Permissions](../benutzer/administration/berechtigungen/index.md), [Management units](../benutzer/verwaltung/organisation/verwaltungen.md) |
| `atrion_master_data` | Master data | `atrion_base`, `contacts`, `l10n_ch_company`, `l10n_ch_address`, `l10n_ch_locality`, `l10n_ch_bank_master`, `l10n_ch_rent_index`, `l10n_ch_zefix` | [Master data](../benutzer/stammdaten/stammdaten-uebersicht.md) |
| `atrion_parties` | Contacts and parties | `atrion_master_data`, `phone_validation`, `base_address_extended`, `partner_company_manual` | [Contacts and parties](../benutzer/verwaltung/kontakte-und-parteien/index.md) |
| `atrion_mandates` | Mandates | `atrion_parties` | [Mandates](../benutzer/verwaltung/mandate/index.md) |
| `atrion_properties` | Portfolio | `atrion_mandates`, `analytic`, `l10n_ch_gwr` | [Portfolio](../benutzer/verwaltung/bestand/index.md), [Overview](../benutzer/verwaltung/uebersicht.md) |
| `atrion_quality` | Data Checks | `atrion_properties` | [Data Checks](../benutzer/datenqualitaet/index.md) |
| `atrion` | atrion (installs the six area modules) | `atrion_base`, `atrion_master_data`, `atrion_parties`, `atrion_mandates`, `atrion_properties`, `atrion_quality` | [atrion](../benutzer/verwaltung/atrion.md) |
| `atrion_api` | API and MCP (two apps) | `atrion` | [API](../api/atrion_api.md) |
| `atrion_ai` | AI | `atrion`, `atrion_api` | [Administration › AI](../benutzer/administration/ki/atrion_ai.md) |
| `atrion_kai` | KAI | `atrion_ai` | [KAI](../benutzer/kai/atrion_kai.md) |
| `atrion_documents` | Documents | `atrion_properties`, `documents`, `report_weasyprint` | [Documents](../benutzer/verwaltung/dokumente/atrion_documents.md) |
| `atrion_inbox` | Inbox | `atrion_documents`, `atrion_ai` | [Inbox](../benutzer/verwaltung/eingang/atrion_inbox.md) |
| `report_weasyprint` | WeasyPrint: PDF | `web` | Makes PDFs in the archive format; no features of its own |
| `atrion_feedback` | atrion Feedback | `web`, `base_setup` | [Working together](../benutzer/im-alltag/zusammenarbeiten/atrion_feedback.md) |
| `atrion_theme` | atrion Theme | `web`, `web_enterprise`, `auth_totp` | Colours, font and favicon of the interface; no functions of its own |
| `atrion_mail` | atrion Mail (installs itself) | `mail`, `auth_signup`, `auth_totp_mail` | Texts of the emails to users (invitation, two-factor, login code); no functions of its own |
| `atrion_du` | atrion Du (installs itself) | `base`, `web`, `mail`, `contacts`, `auth_signup`, `auth_totp` and more | Odoo's own German texts in the «du» form; no functions of its own |

How the modules fit together is described under [atrion and Odoo](aufbau.md), their models under [Data model](datenmodell.md).
