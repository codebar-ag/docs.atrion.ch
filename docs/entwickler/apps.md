---
description: "Alle Module von atrion mit technischem Namen, Abhängigkeiten und der Seite, auf der sie beschrieben sind."
---

# Apps

Alle Module von atrion aus [core.atrion.ch](https://github.com/codebar-ag/core.atrion.ch), in der Reihenfolge der Installation. Die Seite jeder App steht bei ihrem Bereich.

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
| `atrion` | atrion | `mail`, `contacts`, `base_address_extended`, `phone_validation`, `l10n_ch`, `audit_trail`, `atrion_precheck`, `partner_company_manual`, `l10n_ch_person`, `l10n_ch_company`, `l10n_ch_address`, `l10n_ch_locality`, `l10n_ch_bank_master` | [Mandate, Parteien und Kontakte](../benutzer/verwaltung/atrion.md) |
| `atrion_permissions` | Berechtigungen | `atrion` | [Administration › Berechtigungen](../benutzer/administration/berechtigungen/atrion_permissions.md) |
| `atrion_api` | API und MCP (zwei Apps) | `atrion` | [API](../api/atrion_api.md) |
| `atrion_feedback` | atrion Feedback | `web`, `base_setup` | [Zusammenarbeiten](../benutzer/im-alltag/zusammenarbeiten/atrion_feedback.md) |
| `atrion_theme` | atrion Theme | `web`, `web_enterprise` | Farben, Schrift und Favicon der Oberfläche; keine eigenen Funktionen |

Wie die Module zusammenhängen, steht unter [atrion und Odoo](aufbau.md), ihre Modelle unter [Datenmodell](datenmodell.md).
