---
description: "Alle Module von atrion mit technischem Namen, Abhängigkeiten und der Seite, auf der sie beschrieben sind."
---

# Apps

Alle Module von atrion aus [core.atrion.ch](https://github.com/codebar-ag/core.atrion.ch), in der Reihenfolge der Installation. Die Seite jeder App steht bei ihrem Bereich. Kundinnen und Kunden installieren `atrion`; es bringt die sechs Bereichsmodule `atrion_base` bis `atrion_quality` mit, jedes hängt vom vorherigen ab.

| Modul | App | Hängt ab von | Beschrieben unter |
|---|---|---|---|
| `atrion_precheck` | atrion Pre-check | `base`, `web` | [Installation](../installation/atrion_precheck.md) |
| `audit_trail` | Audit | `base`, `web`, `mail` | [Administration › Audit](../benutzer/administration/audit/audit_trail.md) |
| `partner_company_manual` | Firma oder Person | `base` | [Kontakte und Parteien](../benutzer/verwaltung/kontakte-und-parteien/partner_company_manual.md) |
| `l10n_ch_person` | Schweizer Personendaten | `contacts` | [Kontakte und Parteien](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_person.md) |
| `l10n_ch_company` | Schweizer Firmendaten | `contacts` | [Kontakte und Parteien](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_company.md) |
| `l10n_ch_address` | Schweizer Adressen | `contacts`, `base_address_extended` | [Kontakte und Parteien](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_address.md) |
| `l10n_ch_locality` | Ortschaften und Gemeinden | `base_address_extended`, `base_setup` | [Stammdaten](../benutzer/stammdaten/l10n_ch_locality.md) |
| `l10n_ch_bank_master` | Bankenstamm | `base_setup` | [Stammdaten](../benutzer/stammdaten/l10n_ch_bank_master.md) |
| `l10n_ch_rent_index` | Mietzins-Indizes | `base_setup`, `mail`, `l10n_ch_register` | [Stammdaten](../benutzer/stammdaten/l10n_ch_rent_index.md) |
| `l10n_ch_zefix` | Firmen aus ZEFIX | `base_setup`, `l10n_ch_company`, `l10n_ch_register` | [Datenqualität](../benutzer/datenqualitaet/index.md) (UID-Vorschlag) |
| `l10n_ch_gwr` | Gebäude und Wohnungen aus dem GWR | `base` | [Portfolio › GWR](../benutzer/verwaltung/bestand/index.md#gwr) |
| `atrion_base` | Verwaltung (Grundlage), Berechtigungen | `mail`, `l10n_ch`, `audit_trail`, `atrion_precheck`, `l10n_ch_person` | [Berechtigungen](../benutzer/administration/berechtigungen/index.md), [Verwaltungen](../benutzer/verwaltung/organisation/verwaltungen.md) |
| `atrion_master_data` | Stammdaten | `atrion_base`, `contacts`, `l10n_ch_company`, `l10n_ch_address`, `l10n_ch_locality`, `l10n_ch_bank_master`, `l10n_ch_rent_index`, `l10n_ch_zefix` | [Stammdaten](../benutzer/stammdaten/stammdaten-uebersicht.md) |
| `atrion_parties` | Kontakte und Parteien | `atrion_master_data`, `phone_validation`, `base_address_extended`, `partner_company_manual` | [Kontakte und Parteien](../benutzer/verwaltung/kontakte-und-parteien/index.md) |
| `atrion_mandates` | Mandate | `atrion_parties` | [Mandate](../benutzer/verwaltung/mandate/index.md) |
| `atrion_properties` | Portfolio und Übersicht | `atrion_mandates`, `analytic`, `l10n_ch_gwr` | [Portfolio](../benutzer/verwaltung/bestand/index.md), [Übersicht](../benutzer/verwaltung/uebersicht.md) |
| `atrion_quality` | Datenqualität | `atrion_properties` | [Datenqualität](../benutzer/datenqualitaet/index.md) |
| `atrion` | atrion (installiert die sechs Bereichsmodule) | `atrion_base`, `atrion_master_data`, `atrion_parties`, `atrion_mandates`, `atrion_properties`, `atrion_quality` | [atrion](../benutzer/verwaltung/atrion.md) |
| `atrion_api` | API und MCP (zwei Apps) | `atrion` | [API](../api/atrion_api.md) |
| `atrion_ai` | AI | `atrion`, `atrion_api` | [Administration › AI](../benutzer/administration/ki/atrion_ai.md) |
| `atrion_kai` | Kai | `atrion_ai` | [Kai](../benutzer/kai/atrion_kai.md) |
| `atrion_documents` | Dokumente | `atrion_properties`, `documents`, `report_weasyprint` | [Dokumente](../benutzer/verwaltung/dokumente/atrion_documents.md) |
| `atrion_inbox` | Eingang | `atrion_documents`, `atrion_ai` | [Eingang](../benutzer/verwaltung/eingang/atrion_inbox.md) |
| `report_weasyprint` | WeasyPrint: PDF | `web` | Erzeugt PDF im Archivformat; keine eigenen Funktionen |
| `atrion_feedback` | atrion Feedback | `web`, `base_setup` | [Zusammenarbeiten](../benutzer/im-alltag/zusammenarbeiten/atrion_feedback.md) |
| `atrion_theme` | atrion Theme | `web`, `web_enterprise`, `auth_totp` | Farben, Schrift und Favicon der Oberfläche; keine eigenen Funktionen |
| `atrion_mail` | atrion Mail (installiert sich selbst) | `mail`, `auth_signup`, `auth_totp_mail` | Texte der E-Mails an Benutzer (Einladung, Zwei-Faktor, Anmeldecode); keine eigenen Funktionen |
| `atrion_du` | atrion Du (installiert sich selbst) | `base`, `web`, `mail`, `contacts`, `auth_signup`, `auth_totp` und weitere | Odoos eigene deutsche Texte in der Du-Form; keine eigenen Funktionen |

Wie die Module zusammenhängen, steht unter [atrion und Odoo](aufbau.md), ihre Modelle unter [Datenmodell](datenmodell.md).
