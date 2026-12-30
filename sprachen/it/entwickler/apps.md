---
description: "Tutti i moduli di atrion con nome tecnico, dipendenze e la pagina che li descrive."
---

# App

Tutti i moduli di atrion da [core.atrion.ch](https://github.com/codebar-ag/core.atrion.ch), nell'ordine di installazione. La pagina di ogni app si trova nel suo ambito. Un'istanza installa `atrion` con i suoi moduli di ambito, poi le altre app; `odoo atrion_setup --install` fa entrambe le cose. Le dipendenze nella tabella provengono dal codice.

| Modulo | App | Dipende da | Descritto in |
|---|---|---|---|
| `atrion_precheck` | Verifica preliminare atrion | `base`, `web` | [Installazione](../installation/atrion_precheck.md) |
| `audit_trail` | Audit | `base`, `mail`, `web` | [Amministrazione › Audit](../benutzer/administration/audit/audit_trail.md) |
| `partner_company_manual` | Azienda o persona | `base` | [Contatti e parti](../benutzer/verwaltung/kontakte-und-parteien/partner_company_manual.md) |
| `l10n_ch_person` | Dati personali svizzeri | `contacts` | [Contatti e parti](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_person.md) |
| `l10n_ch_company` | Dati aziendali svizzeri | `contacts` | [Contatti e parti](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_company.md) |
| `l10n_ch_address` | Indirizzi svizzeri | `base_address_extended`, `contacts` | [Contatti e parti](../benutzer/verwaltung/kontakte-und-parteien/l10n_ch_address.md) |
| `l10n_ch_locality` | Località e comuni | `base_address_extended`, `base_setup`, `l10n_ch_register` | [Dati di base](../benutzer/stammdaten/l10n_ch_locality.md) |
| `l10n_ch_bank_master` | Anagrafica bancaria | `base_setup`, `l10n_ch_register` | [Dati di base](../benutzer/stammdaten/l10n_ch_bank_master.md) |
| `l10n_ch_register` | Registri svizzeri | `base` | Base comune dei registri: recupero ed esecuzioni; nessuna funzione propria |
| `l10n_ch_rent_index` | Indici delle pigioni | `base_setup`, `l10n_ch_register`, `mail` | [Dati di base](../benutzer/stammdaten/l10n_ch_rent_index.md) |
| `l10n_ch_zefix` | Aziende da ZEFIX | `base_setup`, `l10n_ch_company`, `l10n_ch_register` | [Qualità dei dati](../benutzer/datenqualitaet/index.md) (proposta di IDI) |
| `l10n_ch_gwr` | Edifici e abitazioni dal REA | `l10n_ch_register` | [Patrimonio immobiliare › REA](../benutzer/verwaltung/bestand/index.md#rea) |
| `atrion_base` | Amministrazione (base), Autorizzazioni | `atrion_precheck`, `audit_trail`, `l10n_ch`, `l10n_ch_person`, `mail`, `rpc`, `web_enterprise` | [Autorizzazioni](../benutzer/administration/berechtigungen/index.md), [Amministrazioni](../benutzer/verwaltung/organisation/verwaltungen.md) |
| `atrion_settings` | Impostazioni | `atrion_base` | [Impostazioni](../benutzer/verwaltung/atrion_settings.md) |
| `atrion_master_data` | Dati di base | `atrion_settings`, `contacts`, `l10n_ch_address`, `l10n_ch_bank_master`, `l10n_ch_company`, `l10n_ch_locality`, `l10n_ch_rent_index`, `l10n_ch_zefix` | [Dati di base](../benutzer/stammdaten/stammdaten-uebersicht.md) |
| `atrion_parties` | Contatti e parti | `atrion_master_data`, `base_address_extended`, `partner_company_manual`, `phone_validation` | [Contatti e parti](../benutzer/verwaltung/kontakte-und-parteien/index.md) |
| `atrion_mandates` | Mandati | `atrion_parties` | [Mandati](../benutzer/verwaltung/mandate/index.md) |
| `atrion_properties` | Patrimonio immobiliare | `analytic`, `atrion_mandates`, `l10n_ch_gwr` | [Patrimonio immobiliare](../benutzer/verwaltung/bestand/index.md), [Panoramica](../benutzer/verwaltung/uebersicht.md) |
| `atrion_contracts` | Contratti di locazione | `atrion_properties` | [Contratti di locazione](../benutzer/verwaltung/mietvertraege/atrion_contracts.md) |
| `atrion_quality` | Qualità dei dati | `atrion_contracts` | [Qualità dei dati](../benutzer/datenqualitaet/index.md) |
| `atrion` | atrion (installa i moduli di ambito) | `atrion_accounting`, `atrion_base`, `atrion_contracts`, `atrion_mandates`, `atrion_master_data`, `atrion_parties`, `atrion_properties`, `atrion_quality`, `atrion_receivables`, `atrion_settings` | [atrion](../benutzer/verwaltung/atrion.md) |
| `atrion_accounting` | atrion Contabilità | `account_bank_statement_extract`, `account_invoice_extract`, `account_iso20022`, `accountant`, `atrion_mandates`, `l10n_ch_reports` | Assoggettamento all'IVA e periodo di rendiconto dal mandato; nessuna funzione propria |
| `atrion_receivables` | Crediti | `atrion_accounting`, `atrion_contracts` | [Contabilità](../benutzer/verwaltung/buchhaltung/atrion_receivables.md) |
| `atrion_api` | API e MCP (due app) | `atrion` | [API](../api/atrion_api.md) |
| `atrion_ai` | IA | `atrion`, `atrion_api`, `report_weasyprint` | [Amministrazione › IA](../benutzer/administration/ki/atrion_ai.md) |
| `atrion_kai` | Kai | `atrion_ai` | [Kai](../benutzer/kai/atrion_kai.md) |
| `atrion_documents` | Documenti | `atrion_contracts`, `documents`, `report_weasyprint` | [Documenti](../benutzer/verwaltung/dokumente/atrion_documents.md) |
| `atrion_inbox` | Posta in arrivo | `atrion_ai`, `atrion_contracts`, `atrion_documents` | [Posta in arrivo](../benutzer/verwaltung/eingang/atrion_inbox.md) |
| `atrion_lease_forms` | Moduli per la pigione iniziale | `atrion_documents` | [Contratti di locazione](../benutzer/verwaltung/mietvertraege/atrion_lease_forms.md) |
| `atrion_privacy` | Protezione dei dati | `atrion_ai`, `atrion_api`, `atrion_contracts`, `atrion_documents` | [Amministrazione › Protezione dei dati](../benutzer/administration/datenschutz/atrion_privacy.md) |
| `report_weasyprint` | WeasyPrint: PDF | `web` | Crea i PDF nel formato di archiviazione; nessuna funzione propria |
| `feedback_widget` | Feedback | `base_setup`, `web` | [Collaborare](../benutzer/im-alltag/zusammenarbeiten/feedback_widget.md) |
| `atrion_theme` | atrion Theme | `auth_totp`, `web`, `web_enterprise` | Colori, carattere e favicon dell'interfaccia; nessuna funzione propria |
| `atrion_mail` | atrion Mail (si installa da sé) | `auth_signup`, `auth_totp_mail`, `mail` | Testi delle e-mail agli utenti (invito, autenticazione a due fattori, codice di accesso); nessuna funzione propria |
| `atrion_du` | atrion Du (si installa da sé) | `auth_signup`, `auth_totp`, `base`, `base_import`, `base_setup`, `bus`, `contacts`, `html_editor`, `mail`, `web`, `web_tour` | I testi tedeschi di Odoo nella forma «du»; nessuna funzione propria |
| `atrion_setup` | atrion Setup | `atrion`, `atrion_ai`, `atrion_api`, `atrion_precheck`, `auth_password_policy`, `auth_totp_mail` | Comando `odoo atrion_setup`, configura un'istanza a partire da variabili d'ambiente; nessuna interfaccia |
| `azure_application_insights` | Azure Application Insights | `base` | Segnala errori e durate ad Azure Application Insights se il server lo attiva; atrion non lo installa |

Come i moduli si combinano è descritto in [atrion e Odoo](aufbau.md), i loro modelli in [Modello di dati](datenmodell.md).
