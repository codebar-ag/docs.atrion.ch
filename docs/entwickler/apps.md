---
description: "Alle Module von atrion mit technischem Namen, Abhängigkeiten und der Seite, auf der sie beschrieben sind."
---

# Apps

Alle Module von atrion aus [core.atrion.ch](https://github.com/codebar-ag/core.atrion.ch), in der Reihenfolge der Installation. Die Seite jeder App steht bei ihrem Bereich. Eine Instanz installiert `atrion` mit seinen Bereichsmodulen und danach die übrigen Apps; `odoo atrion_setup --install` macht beides. Die Abhängigkeiten in der Tabelle kommen aus dem Code.

| Modul | App | Hängt ab von | Beschrieben unter |
|---|---|---|---|
| `atrion_precheck` | atrion Pre-check | `base`, `web` | [Installation](../installation/atrion_precheck.md) |
| `audit_trail` | Audit | `base`, `mail`, `web` | [Administration › Audit](../benutzer/administration/audit/audit_trail.md) |
| `partner_company_manual` | Firma oder Person | `base` | [Kontakte und Parteien](../benutzer/verwaltung/kontakte-und-parteien/partner_company_manual.md) |
| `l10n_ch_person` | Schweizer Personendaten | `contacts` | [Kontakte und Parteien](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_person.md) |
| `l10n_ch_company` | Schweizer Firmendaten | `contacts` | [Kontakte und Parteien](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_company.md) |
| `l10n_ch_address` | Schweizer Adressen | `base_address_extended`, `contacts` | [Kontakte und Parteien](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_address.md) |
| `l10n_ch_locality` | Ortschaften und Gemeinden | `base_address_extended`, `base_setup`, `l10n_ch_register` | [Stammdaten](../benutzer/stammdaten/l10n_ch_locality.md) |
| `l10n_ch_bank_master` | Bankenstamm | `base_setup`, `l10n_ch_register` | [Stammdaten](../benutzer/stammdaten/l10n_ch_bank_master.md) |
| `l10n_ch_register` | Schweizer Register | `base` | Gemeinsame Grundlage der Register: Abruf und Lauf; keine eigenen Funktionen |
| `l10n_ch_rent_index` | Mietzins-Indizes | `base_setup`, `l10n_ch_register`, `mail` | [Stammdaten](../benutzer/stammdaten/l10n_ch_rent_index.md) |
| `l10n_ch_zefix` | Firmen aus ZEFIX | `base_setup`, `l10n_ch_company`, `l10n_ch_register` | [Datenqualität](../benutzer/datenqualitaet/index.md) (UID-Vorschlag) |
| `l10n_ch_gwr` | Gebäude und Wohnungen aus dem GWR | `l10n_ch_register` | [Portfolio › GWR](../benutzer/verwaltung/bestand/index.md#gwr) |
| `atrion_base` | Verwaltung (Grundlage), Berechtigungen | `atrion_precheck`, `audit_trail`, `l10n_ch`, `l10n_ch_person`, `mail`, `rpc`, `web_enterprise` | [Berechtigungen](../benutzer/administration/berechtigungen/index.md), [Verwaltungen](../benutzer/verwaltung/organisation/verwaltungen.md) |
| `atrion_settings` | Einstellungen | `atrion_base` | [Einstellungen](../benutzer/verwaltung/atrion_settings.md) |
| `atrion_master_data` | Stammdaten | `atrion_settings`, `contacts`, `l10n_ch_address`, `l10n_ch_bank_master`, `l10n_ch_company`, `l10n_ch_locality`, `l10n_ch_rent_index`, `l10n_ch_zefix` | [Stammdaten](../benutzer/stammdaten/stammdaten-uebersicht.md) |
| `atrion_parties` | Kontakte und Parteien | `atrion_master_data`, `base_address_extended`, `partner_company_manual`, `phone_validation` | [Kontakte und Parteien](../benutzer/verwaltung/kontakte-und-parteien/index.md) |
| `atrion_mandates` | Mandate | `atrion_parties` | [Mandate](../benutzer/verwaltung/mandate/index.md) |
| `atrion_properties` | Portfolio und Übersicht | `analytic`, `atrion_mandates`, `l10n_ch_gwr` | [Portfolio](../benutzer/verwaltung/bestand/index.md), [Übersicht](../benutzer/verwaltung/uebersicht.md) |
| `atrion_contracts` | Mietverträge | `atrion_properties` | [Mietverträge](../benutzer/verwaltung/mietvertraege/atrion_contracts.md) |
| `atrion_quality` | Datenqualität | `atrion_contracts` | [Datenqualität](../benutzer/datenqualitaet/index.md) |
| `atrion` | atrion (installiert die Bereichsmodule) | `atrion_accounting`, `atrion_base`, `atrion_contracts`, `atrion_mandates`, `atrion_master_data`, `atrion_parties`, `atrion_properties`, `atrion_quality`, `atrion_receivables`, `atrion_settings` | [atrion](../benutzer/verwaltung/atrion.md) |
| `atrion_accounting` | atrion Buchhaltung | `account_bank_statement_extract`, `account_invoice_extract`, `account_iso20022`, `accountant`, `atrion_mandates`, `l10n_ch_reports` | MWST-Pflicht und Abrechnungsperiode aus dem Mandat; keine eigenen Funktionen |
| `atrion_receivables` | Forderungen | `atrion_accounting`, `atrion_contracts` | [Buchhaltung](../benutzer/verwaltung/buchhaltung/atrion_receivables.md) |
| `atrion_api` | API und MCP (zwei Apps) | `atrion` | [API](../api/atrion_api.md) |
| `atrion_ai` | KI | `atrion`, `atrion_api`, `report_weasyprint` | [Administration › KI](../benutzer/administration/ki/atrion_ai.md) |
| `atrion_kai` | Kai | `atrion_ai` | [Kai](../benutzer/kai/atrion_kai.md) |
| `atrion_documents` | Dokumente | `atrion_contracts`, `documents`, `report_weasyprint` | [Dokumente](../benutzer/verwaltung/dokumente/atrion_documents.md) |
| `atrion_inbox` | Eingang | `atrion_ai`, `atrion_contracts`, `atrion_documents` | [Eingang](../benutzer/verwaltung/eingang/atrion_inbox.md) |
| `atrion_lease_forms` | Formulare zum Anfangsmietzins | `atrion_documents` | [Mietverträge](../benutzer/verwaltung/mietvertraege/atrion_lease_forms.md) |
| `atrion_privacy` | Datenschutz | `atrion_ai`, `atrion_api`, `atrion_contracts`, `atrion_documents` | [Administration › Datenschutz](../benutzer/administration/datenschutz/atrion_privacy.md) |
| `report_weasyprint` | WeasyPrint: PDF | `web` | Erzeugt PDF im Archivformat; keine eigenen Funktionen |
| `feedback_widget` | Feedback | `base_setup`, `web` | [Zusammenarbeiten](../benutzer/im-alltag/zusammenarbeiten/feedback_widget.md) |
| `atrion_theme` | atrion Theme | `auth_totp`, `web`, `web_enterprise` | Farben, Schrift und Favicon der Oberfläche; keine eigenen Funktionen |
| `atrion_mail` | atrion Mail (installiert sich selbst) | `auth_signup`, `auth_totp_mail`, `mail` | Texte der E-Mails an Benutzer (Einladung, Zwei-Faktor, Anmeldecode); keine eigenen Funktionen |
| `atrion_du` | atrion Du (installiert sich selbst) | `auth_signup`, `auth_totp`, `base`, `base_import`, `base_setup`, `bus`, `contacts`, `html_editor`, `mail`, `web`, `web_tour` | Odoos eigene deutsche Texte in der Du-Form; keine eigenen Funktionen |
| `atrion_setup` | atrion Setup | `atrion`, `atrion_ai`, `atrion_api`, `atrion_precheck`, `auth_password_policy`, `auth_totp_mail` | Befehl `odoo atrion_setup`, richtet eine Instanz aus Umgebungsvariablen ein; keine Oberfläche |
| `azure_application_insights` | Azure Application Insights | `base` | Meldet Fehler und Laufzeiten an Azure Application Insights, wenn der Server es einschaltet; atrion installiert es nicht |

Wie die Module zusammenhängen, steht unter [atrion und Odoo](aufbau.md), ihre Modelle unter [Datenmodell](datenmodell.md).
