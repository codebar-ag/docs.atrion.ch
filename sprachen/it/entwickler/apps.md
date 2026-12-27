---
description: "Tutti i moduli di atrion con nome tecnico, dipendenze e la pagina che li descrive."
---

# App

Tutti i moduli di atrion da [core.atrion.ch](https://github.com/codebar-ag/core.atrion.ch), nell'ordine di installazione. La pagina di ogni app si trova nel suo ambito. I clienti installano `atrion`; porta con sé i sei moduli di ambito da `atrion_base` a `atrion_quality`, ognuno dipendente dal precedente.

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
| `l10n_ch_rent_index` | Indici delle pigioni | `base_setup`, `mail`, `l10n_ch_register` | [Dati di base](../benutzer/stammdaten/l10n_ch_rent_index.md) |
| `l10n_ch_zefix` | Aziende da ZEFIX | `base_setup`, `l10n_ch_company`, `l10n_ch_register` | [Qualità dei dati](../benutzer/datenqualitaet/index.md) (proposta di IDI) |
| `l10n_ch_gwr` | Edifici e abitazioni dal REA | `base` | [Patrimonio immobiliare › GWR](../benutzer/verwaltung/bestand/index.md#gwr) |
| `atrion_base` | Amministrazione (base), Autorizzazioni | `mail`, `l10n_ch`, `audit_trail`, `atrion_precheck`, `l10n_ch_person` | [Autorizzazioni](../benutzer/administration/berechtigungen/index.md), [Amministrazioni](../benutzer/verwaltung/organisation/verwaltungen.md) |
| `atrion_master_data` | Dati di base | `atrion_base`, `contacts`, `l10n_ch_company`, `l10n_ch_address`, `l10n_ch_locality`, `l10n_ch_bank_master`, `l10n_ch_rent_index`, `l10n_ch_zefix` | [Dati di base](../benutzer/stammdaten/stammdaten-uebersicht.md) |
| `atrion_parties` | Contatti e parti | `atrion_master_data`, `phone_validation`, `base_address_extended`, `partner_company_manual` | [Contatti e parti](../benutzer/verwaltung/kontakte-und-parteien/index.md) |
| `atrion_mandates` | Mandati | `atrion_parties` | [Mandati](../benutzer/verwaltung/mandate/index.md) |
| `atrion_properties` | Patrimonio immobiliare | `atrion_mandates`, `analytic`, `l10n_ch_gwr` | [Patrimonio immobiliare](../benutzer/verwaltung/bestand/index.md), [Panoramica](../benutzer/verwaltung/uebersicht.md) |
| `atrion_quality` | Qualità dei dati | `atrion_properties` | [Qualità dei dati](../benutzer/datenqualitaet/index.md) |
| `atrion` | atrion (installa i sei moduli di ambito) | `atrion_base`, `atrion_master_data`, `atrion_parties`, `atrion_mandates`, `atrion_properties`, `atrion_quality` | [atrion](../benutzer/verwaltung/atrion.md) |
| `atrion_api` | API e MCP (due app) | `atrion` | [API](../api/atrion_api.md) |
| `atrion_ai` | AI | `atrion`, `atrion_api` | [Amministrazione › AI](../benutzer/administration/ki/atrion_ai.md) |
| `atrion_kai` | KAI | `atrion_ai` | [KAI](../benutzer/kai/atrion_kai.md) |
| `atrion_documents` | Documenti | `atrion_properties`, `documents`, `report_weasyprint` | [Documenti](../benutzer/verwaltung/dokumente/atrion_documents.md) |
| `atrion_inbox` | Posta in arrivo | `atrion_documents`, `atrion_ai` | [Posta in arrivo](../benutzer/verwaltung/eingang/atrion_inbox.md) |
| `report_weasyprint` | WeasyPrint: PDF | `web` | Crea i PDF nel formato di archiviazione; nessuna funzione propria |
| `atrion_feedback` | atrion Feedback | `web`, `base_setup` | [Collaborare](../benutzer/im-alltag/zusammenarbeiten/atrion_feedback.md) |
| `atrion_theme` | atrion Theme | `web`, `web_enterprise`, `auth_totp` | Colori, carattere e favicon dell'interfaccia; nessuna funzione propria |
| `atrion_mail` | atrion Mail (si installa da sé) | `mail`, `auth_signup`, `auth_totp_mail` | Testi delle e-mail agli utenti (invito, autenticazione a due fattori, codice di accesso); nessuna funzione propria |
| `atrion_du` | atrion Du (si installa da sé) | `base`, `web`, `mail`, `contacts`, `auth_signup`, `auth_totp` e altri | I testi tedeschi di Odoo nella forma «du»; nessuna funzione propria |

Come i moduli si combinano è descritto in [atrion e Odoo](aufbau.md), i loro modelli in [Modello di dati](datenmodell.md).
