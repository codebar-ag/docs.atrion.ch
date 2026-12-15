---
description: "Tutti i moduli di atrion con nome tecnico, dipendenze e la pagina che li descrive."
---

# App

Tutti i moduli di atrion da [core.atrion.ch](https://github.com/codebar-ag/core.atrion.ch), nell'ordine di installazione. La pagina di ogni app si trova nel suo ambito.

| Modulo | App | Dipende da | Descritto in |
|---|---|---|---|
| `atrion_precheck` | Verifica preliminare atrion | `base`, `web` | [Installazione](../installation/atrion_precheck.md) |
| `audit_trail` | Audit | `base`, `web`, `mail` | [Amministrazione › Audit](../benutzer/administration/audit/audit_trail.md) |
| `partner_company_manual` | Azienda o persona | `base` | [Contatti e parti](../benutzer/verwaltung/kontakte-und-parteien/partner_company_manual.md) |
| `l10n_ch_person` | Dati personali svizzeri | `contacts` | [Contatti e parti](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_person.md) |
| `l10n_ch_company` | Dati aziendali svizzeri | `contacts` | [Contatti e parti](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_company.md) |
| `l10n_ch_address` | Indirizzi svizzeri | `contacts`, `base_address_extended` | [Contatti e parti](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_address.md) |
| `l10n_ch_locality` | Località e comuni | `base_address_extended`, `base_setup` | [Dati di base](../benutzer/stammdaten/l10n_ch_locality.md) |
| `l10n_ch_bank_master` | Anagrafica bancaria | `base_setup` | [Dati di base](../benutzer/stammdaten/l10n_ch_bank_master.md) |
| `atrion` | atrion | `mail`, `contacts`, `base_address_extended`, `phone_validation`, `l10n_ch`, `audit_trail`, `atrion_precheck`, `partner_company_manual`, `l10n_ch_person`, `l10n_ch_company`, `l10n_ch_address`, `l10n_ch_locality`, `l10n_ch_bank_master` | [Mandati, parti e contatti](../benutzer/verwaltung/atrion.md) |
| `atrion_permissions` | Autorizzazioni | `atrion` | [Amministrazione › Autorizzazioni](../benutzer/administration/berechtigungen/atrion_permissions.md) |
| `atrion_api` | API e MCP (due app) | `atrion` | [API](../api/atrion_api.md) |
| `atrion_feedback` | atrion Feedback | `web`, `base_setup` | [Collaborare](../benutzer/im-alltag/zusammenarbeiten/atrion_feedback.md) |
| `atrion_theme` | atrion Theme | `web`, `web_enterprise` | Colori, carattere e favicon dell'interfaccia; nessuna funzione propria |

Come i moduli si combinano è descritto in [atrion e Odoo](aufbau.md), i loro modelli in [Modello di dati](datenmodell.md).
