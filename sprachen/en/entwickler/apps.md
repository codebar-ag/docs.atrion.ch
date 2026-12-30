---
description: "All modules of atrion with technical name, dependencies and the page on which they are described."
---

# Apps

All modules of atrion from [core.atrion.ch](https://github.com/codebar-ag/core.atrion.ch), in installation order. The page of every app is in its area. An instance installs `atrion` with its area modules, then the other apps; `odoo atrion_setup --install` does both. The dependencies in the table come from the code.

| Module | App | Depends on | Described under |
|---|---|---|---|
| `atrion_precheck` | atrion Pre-check | `base`, `web` | [Installation](../installation/atrion_precheck.md) |
| `audit_trail` | Audit | `base`, `mail`, `web` | [Administration › Audit](../benutzer/administration/audit/audit_trail.md) |
| `partner_company_manual` | Company or Person | `base` | [Contacts and parties](../benutzer/verwaltung/kontakte-und-parteien/partner_company_manual.md) |
| `l10n_ch_person` | Swiss personal data | `contacts` | [Contacts and parties](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_person.md) |
| `l10n_ch_company` | Swiss company data | `contacts` | [Contacts and parties](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_company.md) |
| `l10n_ch_address` | Swiss addresses | `base_address_extended`, `contacts` | [Contacts and parties](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_address.md) |
| `l10n_ch_locality` | Localities and municipalities | `base_address_extended`, `base_setup`, `l10n_ch_register` | [Master data](../benutzer/stammdaten/l10n_ch_locality.md) |
| `l10n_ch_bank_master` | Bank master | `base_setup`, `l10n_ch_register` | [Master data](../benutzer/stammdaten/l10n_ch_bank_master.md) |
| `l10n_ch_register` | Swiss registers | `base` | Common base of the registers: retrieval and runs; no features of its own |
| `l10n_ch_rent_index` | Rent indexes | `base_setup`, `l10n_ch_register`, `mail` | [Master data](../benutzer/stammdaten/l10n_ch_rent_index.md) |
| `l10n_ch_zefix` | Companies from ZEFIX | `base_setup`, `l10n_ch_company`, `l10n_ch_register` | [Data Checks](../benutzer/datenqualitaet/index.md) (UID proposal) |
| `l10n_ch_gwr` | Buildings and dwellings from the GWR | `l10n_ch_register` | [Portfolio › GWR](../benutzer/verwaltung/bestand/index.md#gwr) |
| `atrion_base` | Management (foundation), Permissions | `atrion_precheck`, `audit_trail`, `l10n_ch`, `l10n_ch_person`, `mail`, `rpc`, `web_enterprise` | [Permissions](../benutzer/administration/berechtigungen/index.md), [Management units](../benutzer/verwaltung/organisation/verwaltungen.md) |
| `atrion_settings` | Settings | `atrion_base` | [Settings](../benutzer/verwaltung/atrion_settings.md) |
| `atrion_master_data` | Master data | `atrion_settings`, `contacts`, `l10n_ch_address`, `l10n_ch_bank_master`, `l10n_ch_company`, `l10n_ch_locality`, `l10n_ch_rent_index`, `l10n_ch_zefix` | [Master data](../benutzer/stammdaten/stammdaten-uebersicht.md) |
| `atrion_parties` | Contacts and parties | `atrion_master_data`, `base_address_extended`, `partner_company_manual`, `phone_validation` | [Contacts and parties](../benutzer/verwaltung/kontakte-und-parteien/index.md) |
| `atrion_mandates` | Mandates | `atrion_parties` | [Mandates](../benutzer/verwaltung/mandate/index.md) |
| `atrion_properties` | Portfolio | `analytic`, `atrion_mandates`, `l10n_ch_gwr` | [Portfolio](../benutzer/verwaltung/bestand/index.md), [Overview](../benutzer/verwaltung/uebersicht.md) |
| `atrion_contracts` | Leases | `atrion_properties` | [Leases](../benutzer/verwaltung/mietvertraege/atrion_contracts.md) |
| `atrion_quality` | Data Checks | `atrion_contracts` | [Data Checks](../benutzer/datenqualitaet/index.md) |
| `atrion` | atrion (installs the area modules) | `atrion_accounting`, `atrion_base`, `atrion_contracts`, `atrion_mandates`, `atrion_master_data`, `atrion_parties`, `atrion_properties`, `atrion_quality`, `atrion_receivables`, `atrion_settings` | [atrion](../benutzer/verwaltung/atrion.md) |
| `atrion_accounting` | atrion Accounting | `account_bank_statement_extract`, `account_invoice_extract`, `account_iso20022`, `accountant`, `atrion_mandates`, `l10n_ch_reports` | VAT liability and VAT period from the mandate; no features of its own |
| `atrion_receivables` | Receivables | `atrion_accounting`, `atrion_contracts` | [Accounting](../benutzer/verwaltung/buchhaltung/atrion_receivables.md) |
| `atrion_api` | API and MCP (two apps) | `atrion` | [API](../api/atrion_api.md) |
| `atrion_ai` | AI | `atrion`, `atrion_api`, `report_weasyprint` | [Administration › AI](../benutzer/administration/ki/atrion_ai.md) |
| `atrion_kai` | Kai | `atrion_ai` | [Kai](../benutzer/kai/atrion_kai.md) |
| `atrion_documents` | Documents | `atrion_contracts`, `documents`, `report_weasyprint` | [Documents](../benutzer/verwaltung/dokumente/atrion_documents.md) |
| `atrion_inbox` | Inbox | `atrion_ai`, `atrion_contracts`, `atrion_documents` | [Inbox](../benutzer/verwaltung/eingang/atrion_inbox.md) |
| `atrion_lease_forms` | Forms for the initial rent | `atrion_documents` | [Leases](../benutzer/verwaltung/mietvertraege/atrion_lease_forms.md) |
| `atrion_privacy` | Data protection | `atrion_ai`, `atrion_api`, `atrion_contracts`, `atrion_documents` | [Administration › Data protection](../benutzer/administration/datenschutz/atrion_privacy.md) |
| `report_weasyprint` | WeasyPrint: PDF | `web` | Makes PDFs in the archive format; no features of its own |
| `feedback_widget` | Feedback | `base_setup`, `web` | [Working together](../benutzer/im-alltag/zusammenarbeiten/feedback_widget.md) |
| `atrion_theme` | atrion Theme | `auth_totp`, `web`, `web_enterprise` | Colours, font and favicon of the interface; no functions of its own |
| `atrion_mail` | atrion Mail (installs itself) | `auth_signup`, `auth_totp_mail`, `mail` | Texts of the emails to users (invitation, two-factor, login code); no functions of its own |
| `atrion_du` | atrion Du (installs itself) | `auth_signup`, `auth_totp`, `base`, `base_import`, `base_setup`, `bus`, `contacts`, `html_editor`, `mail`, `web`, `web_tour` | Odoo's own German texts in the «du» form; no functions of its own |
| `atrion_setup` | atrion Setup | `atrion`, `atrion_ai`, `atrion_api`, `atrion_precheck`, `auth_password_policy`, `auth_totp_mail` | Command `odoo atrion_setup`, sets up an instance from environment variables; no interface |
| `azure_application_insights` | Azure Application Insights | `base` | Reports errors and timings to Azure Application Insights when the server switches it on; atrion does not install it |

How the modules fit together is described under [atrion and Odoo](aufbau.md), their models under [Data model](datenmodell.md).
