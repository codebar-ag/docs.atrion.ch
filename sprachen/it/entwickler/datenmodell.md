---
description: "Il modello di dati di atrion: mandati, parti, contatti, dati di base e interfaccia con tutti i campi, generato dal codice."
---

<!-- Erzeugt von scripts/gen_datenmodell.py aus docs/entwickler/datenmodell.json, bitte nicht von Hand ändern. -->

# Modello di dati

I modelli che atrion aggiunge a Odoo, con tutti i loro campi. I campi di Odoo stesso non figurano qui. Come atrion si basa su Odoo è descritto in [atrion e Odoo](aufbau.md).

## Panoramica

I riferimenti più importanti (`many2one`). Mandato è `atrion.mandate`, parte `atrion.party`, appartenenza `atrion.party.membership`, contatto `res.partner`, azienda `res.company`, amministrazione `atrion.management.unit`. Un mandato ha come titolare un contatto o una parte.

```mermaid
erDiagram
    Mandato }o--|| Azienda : "azienda propria"
    Mandato }o--|| Amministrazione : "amministrazione"
    Mandato }o--o| Contatto : "titolare"
    Mandato }o--o| Parte : "titolare"
    Parte }o--|| Contatto : "indirizzo"
    Appartenenza }o--|| Parte : "parte"
    Appartenenza }o--|| Contatto : "membro"
    Comunicazione }o--|| Contatto : "contatto"
    Amministrazione }o--|| Azienda : "società di amministrazione"
    Mandato }o--o| Team : "team"
```

**Chiavi di importazione.** Ogni modello di business eredita `atrion.import.mixin` con `import_source`, `import_internal_key`, `import_reference`, `import_date` e `import_run_id`. Per `res.partner` e `res.partner.bank` si chiamano `atrion_import_…`. Le tabelle qui sotto li omettono.

## Mandati

Un mandato è un immobile amministrato. Ogni mandato ha la propria azienda Odoo (`res.company`) per la contabilità.

### atrion.mandate

atrion: mandato. Modulo `atrion, atrion_api`, eredita `atrion.import.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `company_id` | → `res.company` | sì | Company |
| `date_end` | date |  | End of management |
| `date_start` | date | sì | Start of management |
| `lang` | selection | sì | Language |
| `legal_owner_contact_id` | → `res.partner` |  | Legal owner (contact) |
| `legal_owner_membership_ids` | ⇇ `atrion.party.membership` |  | Members of the party *(calcolato)* |
| `legal_owner_partner_id` | → `res.partner` |  | Owner address: The contact itself, or the address contact of the party; it is the address of the company. |
| `legal_owner_party_id` | → `atrion.party` |  | Legal owner (party) |
| `legal_owner_type` | selection | sì | Legal owner is a |
| `management_company_id` | → `res.company` | sì | Managed by |
| `management_scope_id` | → `atrion.master.management.scope` | sì | Kind of management |
| `management_unit_id` | → `atrion.management.unit` | sì | Management unit |
| `mandate_type_id` | → `atrion.master.mandate.type` | sì | Mandate type |
| `number` | char | sì | Number |
| `opened_at` | datetime |  | Opened at |
| `opened_by_id` | → `res.users` |  | Opened by |
| `opened_channel` | selection |  | Opened through |
| `retention_years` | integer | sì | Retention (years): At least 10 years (Swiss Code of Obligations, art. 958f). |
| `state_code` | char |  | Status code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(calcolato)* |
| `state_id` | → `atrion.master.mandate.state` | sì | Status |
| `team_id` | → `atrion.team` |  | Team: The team that looks after this mandate. |
| `termination_date` | date |  | Terminated on |
| `termination_reason_id` | → `atrion.master.termination.reason` |  | Termination reason |
| `vat_option` | boolean |  | Opted for VAT |


## Parti e appartenenze

Una parte è una persona, un'azienda o una comunione (ad esempio una comunione ereditaria). I suoi membri sono contatti con ruolo, quota e periodo.

### atrion.party

atrion: party. Modulo `atrion`, eredita `atrion.import.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `community_type_id` | → `atrion.master.community.type` |  | Kind of community |
| `member_ids` | ⇄ `res.partner` |  | Current members *(calcolato)* |
| `membership_ids` | ⇇ `atrion.party.membership` |  | Memberships |
| `number` | char |  | Number: Given from the sequence atrion.party.number when the party is created. |
| `partner_id` | → `res.partner` | sì | Address: Letters and invoices go to this contact. For a person or company it is the contact itself. |
| `party_letter_salutation` | char |  | Party letter salutation *(calcolato)* |
| `party_salutation` | char |  | Party salutation *(calcolato)* |
| `party_type_code` | char |  | Type code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(calcolato)* |
| `party_type_id` | → `atrion.master.party.type` | sì | Type |


### atrion.party.membership

atrion: party membership. Modulo `atrion`, eredita `atrion.import.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `contact_id` | → `res.partner` | sì | Member |
| `correction_note` | text |  | Correction note |
| `date_end` | date |  | Member until |
| `date_start` | date | sì | Member from |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | End reason |
| `is_current` | boolean |  | Current *(calcolato)* |
| `party_id` | → `atrion.party` | sì | Party |
| `role_id` | → `atrion.master.membership.role` | sì | Role |
| `share` | float |  | Share: Fraction between 0 and 1, for example a co-ownership quota. |


## Contatti

I contatti sono i `res.partner` di Odoo. atrion aggiunge campi con il prefisso `atrion_` e gestisce i canali di comunicazione in un modello proprio.

### res.partner

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_communication_ids` | ⇇ `atrion.communication` |  | Communication |
| `atrion_is_party_address` | boolean |  | Address of a community: The address contact of a community party; it is never a member itself. |
| `atrion_managed` | boolean |  | atrion contact: Set by atrion when it uses this contact. atrion screens, REST and MCP show only these. |
| `atrion_membership_ids` | ⇇ `atrion.party.membership` |  | Party memberships |
| `atrion_merged_ids` | ⇇ `atrion.merged.contact` |  | Merged contacts: Duplicates merged into this contact, with the import keys a later import run finds it by. |
| `atrion_name_key` | char |  | Name for duplicate search |
| `atrion_notification_channel_id` | → `atrion.master.notification.channel` |  | Notification channel: How letters and notices reach the contact. |
| `atrion_party_id` | → `atrion.party` |  | Party of this address *(calcolato)* |
| `atrion_search_key` | char |  | Search key: Short name to find the contact quickly. |
| `company_type` | selection |  | Tipo di contatto: Passa da persona a ditta e viceversa; equivale a «È un'azienda». *(calcolato)* |
| `industry_id` | → `res.partner.industry` |  | Settore: Industry of a company or occupation of a person; maintained in Stammdaten. |
| `is_company` | boolean |  | È un'azienda: Spunta se il contatto è un'azienda, altrimenti è una persona |
| `l10n_ch_academic_title` | char |  | Titolo accademico: Per esempio Dr. o Prof. |
| `l10n_ch_address_block` | text |  | Blocco indirizzo: Blocco destinatario secondo le regole della Posta Svizzera. |
| `l10n_ch_address_block_manual` | boolean |  | Blocco indirizzo manuale: Mantenere il blocco indirizzo come inserito; non viene più generato. |
| `l10n_ch_address_block_warning` | char |  | Avviso sul blocco indirizzo *(calcolato)* |
| `l10n_ch_address_type_id` | → `l10n_ch.address.type` |  | Tipo di indirizzo: Salvato nel campo tipo di Odoo, che Odoo usa per gli indirizzi di fatturazione e di consegna. *(calcolato)* |
| `l10n_ch_bfs_number` | integer |  | Numero UST *(calcolato)* |
| `l10n_ch_call_name` | char |  | Nome d'uso: Nome con cui la persona è chiamata (eCH-0011 callName). |
| `l10n_ch_canton_of_origin_id` | → `res.country.state` |  | Cantone di attinenza |
| `l10n_ch_care_of` | char |  | c/o |
| `l10n_ch_commercial_register` | char |  | Numero di registro di commercio: Ad esempio CH-020.3.012.345-6. |
| `l10n_ch_date_end` | date |  | Valido fino al |
| `l10n_ch_date_of_birth` | date |  | Data di nascita |
| `l10n_ch_date_of_death` | date |  | Data di decesso |
| `l10n_ch_date_start` | date |  | Valido dal |
| `l10n_ch_employer` | char |  | Datore di lavoro |
| `l10n_ch_first_name` | char |  | Nome |
| `l10n_ch_gender_id` | → `l10n_ch.gender` |  | Sesso |
| `l10n_ch_house_number_suffix` | char |  | Complemento del numero civico: Per esempio a in 12a. |
| `l10n_ch_is_swiss` | boolean |  | Cittadino/a svizzero/a *(calcolato)* |
| `l10n_ch_last_name` | char |  | Cognome |
| `l10n_ch_legal_form_id` | → `l10n_ch.legal.form` |  | Forma giuridica |
| `l10n_ch_legal_form_registered` | boolean |  | Nel registro di commercio: Forme giuridiche del gruppo 01, iscritte nel registro di commercio. *(calcolato)* |
| `l10n_ch_letter_salutation` | char |  | Formula di saluto *(calcolato)* |
| `l10n_ch_marital_status_id` | → `l10n_ch.marital.status` |  | Stato civile |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Comune: Comune dell'indirizzo, secondo l'elenco ufficiale delle località. |
| `l10n_ch_name_addition` | char |  | Complemento del nome: Riga supplementare nel blocco indirizzo. |
| `l10n_ch_nationality_id` | → `res.country` |  | Nazionalità |
| `l10n_ch_place_of_origin` | char |  | Luogo di attinenza: Per i cittadini svizzeri; più luoghi separati da virgola, il cantone di attinenza si riferisce al primo. |
| `l10n_ch_po_box` | char |  | Casella postale: Numero della casella postale. |
| `l10n_ch_po_box_only` | boolean |  | Casella postale senza numero |
| `l10n_ch_reported_date` | date |  | Comunicato il: Quando è stato comunicato il cambiamento d'indirizzo. |
| `l10n_ch_residence_permit_agreement` | selection |  | Permesso secondo l'accordo: Sottocategoria secondo eCH-0006; vuota se non nota. |
| `l10n_ch_residence_permit_expired` | boolean |  | Permesso per stranieri scaduto *(calcolato)* |
| `l10n_ch_residence_permit_id` | → `l10n_ch.residence.permit` |  | Permesso per stranieri |
| `l10n_ch_residence_permit_until` | date |  | Permesso per stranieri valido fino al |
| `l10n_ch_salutation` | char |  | Appellativo *(calcolato)* |
| `l10n_ch_uid` | char |  | IDI: Numero d'identificazione delle imprese (IDI), CHE-123.456.789. Conservato nell'identificativo CH_EN. |
| `type` | selection |  | Tipologia indirizzo |


### atrion.communication

atrion: communication. Modulo `atrion`, eredita `atrion.import.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `communication_type_code` | char |  | Type code: Fixed technical key; REST, MCP and the importer refer to the value by it. *(calcolato)* |
| `communication_type_id` | → `atrion.master.communication.type` | sì | Type |
| `is_default` | boolean |  | Default: Default of its type; phone and email go to the contact. |
| `note` | char |  | Note: For example: only in the evening. |
| `partner_id` | → `res.partner` | sì | Contact |
| `sequence` | integer |  | Sequence |
| `value` | char | sì | Value |


### res.partner.bank

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_date_end` | date |  | Valid until |
| `atrion_date_start` | date |  | Valid from |
| `atrion_holder_address` | char |  | Holder address: Address of a different account holder. |
| `atrion_note` | char |  | Note |
| `atrion_usage_id` | → `atrion.master.bank.usage` |  | Usage |
| `l10n_ch_bank_id` | → `l10n_ch.bank` |  | Banca (anagrafica): La banca dell'IID nell'anagrafica bancaria di SIX, ricavata dall'IBAN. |
| `l10n_ch_bank_notice` | selection |  | Avviso sulla banca |
| `l10n_ch_bank_notice_text` | char |  | Testo dell'avviso sulla banca *(calcolato)* |
| `l10n_ch_iid` | integer |  | IID: Posizioni da 5 a 9 di un IBAN svizzero o del Liechtenstein. |


## Organizzazione

La società di amministrazione è l'unica `res.company` con `atrion_is_management_company`. Le amministrazioni la suddividono in unità. I team (app Autorizzazioni) seguono i mandati.

### res.company

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_is_management_company` | boolean |  | Management company: The real estate management firm itself, as opposed to the companies of its mandates. |
| `atrion_mandate_id` | → `atrion.mandate` |  | Mandate: Set for the company of a mandate. |


### atrion.management.unit

atrion: management unit. Modulo `atrion`, eredita `atrion.master.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `code` | char | sì | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(calcolato)* |
| `management_company_id` | → `res.company` | sì | Management company |
| `name` | char | sì | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(calcolato)* |
| `partner_id` | → `res.partner` |  | Address: Address and sender of letters from this unit. |
| `sequence` | integer |  | Sequence |
| `team_ids` | ⇄ `atrion.team` |  | Teams: The teams that work for this management unit. |
| `user_ids` | ⇄ `res.users` |  | Users: atrion Users who see the mandates of this management unit. |


### atrion.team

atrion: team. Modulo `atrion`, eredita `atrion.import.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `clerk_user_id` | → `res.users` |  | Clerk |
| `code` | char |  | Code: Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `email` | char |  | E-mail |
| `management_unit_ids` | ⇄ `atrion.management.unit` |  | Management units: The management units the team works for. |
| `mandate_count` | integer |  | Number of mandates *(calcolato)* |
| `mandate_ids` | ⇇ `atrion.mandate` |  | Mandates |
| `member_ids` | ⇄ `res.users` |  | Members |
| `name` | char | sì | Name |
| `phone` | char |  | Phone |
| `responsible_user_id` | → `res.users` |  | Responsible |
| `sequence` | integer |  | Sequence |


### res.users

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_management_unit_ids` | ⇄ `atrion.management.unit` |  | Management units: An atrion User sees the mandates of these management units only. |
| `atrion_team_ids` | ⇄ `atrion.team` |  | Teams: The teams the user is a member of. |


## Importazione

Un'importazione raggruppa tutte le scritture di una migrazione da un sistema precedente e si può annullare.

### atrion.import.run

atrion: import run. Modulo `atrion`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `date_end` | datetime |  | Finished |
| `date_start` | datetime | sì | Started |
| `kind` | selection | sì | Kind |
| `report` | json |  | Report: Counts per kind of data; no values of records. |
| `source` | selection | sì | Import source |
| `state` | selection | sì | Status |
| `user_id` | → `res.users` | sì | Started by |


## Dati di base

Tutti gli elenchi di selezione hanno gli stessi campi di `atrion.master.mixin`. Gli elenchi bloccati (`atrion.master.locked.mixin`) sono forniti con atrion e non si possono modificare; i programmi si riferiscono ai loro valori tramite `code`.

| Modello | Descrizione | Modificabile |
|---|---|---|
| `atrion.master.bank.usage` | bank account usage | no, bloccato |
| `atrion.master.communication.type` | communication type | no, bloccato |
| `atrion.master.community.type` | kind of community | no, bloccato |
| `atrion.master.management.scope` | kind of management | no, bloccato |
| `atrion.master.mandate.state` | mandate status | no, bloccato |
| `atrion.master.mandate.type` | mandate type | no, bloccato |
| `atrion.master.membership.end.reason` | membership end reason | no, bloccato |
| `atrion.master.membership.role` | membership role | no, bloccato |
| `atrion.master.notification.channel` | notification channel | no, bloccato |
| `atrion.master.party.type` | party type | no, bloccato |
| `atrion.master.termination.reason` | termination reason | no, bloccato |

Campi comuni:

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Active |
| `code` | char | sì | Code: Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `locked` | boolean |  | Locked: Delivered with atrion and read-only: atrion relies on its codes. *(calcolato)* |
| `name` | char | sì | Name |
| `name_translations` | html |  | Translations: The name in every active language. *(calcolato)* |
| `sequence` | integer |  | Sequence |

## Registri svizzeri

Gli elenchi ufficiali dei moduli `l10n_ch_locality` (numeri postali di swisstopo, comuni e distretti dell'UST) e `l10n_ch_bank_master` (anagrafica bancaria di SIX). Un'esecuzione mensile li confronta con la fonte e scrive un protocollo; nulla viene eliminato, le voci scomparse vengono archiviate. I contatti rimandano al loro comune tramite `l10n_ch_municipality_id`, i conti bancari all'anagrafica bancaria tramite `l10n_ch_bank_id`.

### res.city

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `l10n_ch_additional_number` | char |  | Cifra supplementare: Due cifre che distinguono le località con lo stesso numero postale. |
| `l10n_ch_bfs_number` | integer |  | Numero UST: Comune con la quota maggiore degli indirizzi della località. |
| `l10n_ch_changed_on` | date |  | Ultima modifica: Data dell'aggiornamento che ha modificato per ultimo un valore della fonte. |
| `l10n_ch_coord_e` | float |  | Est (MN95) |
| `l10n_ch_coord_n` | float |  | Nord (MN95) |
| `l10n_ch_language` | selection |  | Lingua |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Comune |
| `l10n_ch_municipality_ids` | ⇄ `l10n_ch.municipality` |  | Tutti i comuni: Tutti i comuni in cui si estende la località. |
| `l10n_ch_run_id` | → `l10n_ch.locality.run` |  | Ultimo aggiornamento |
| `l10n_ch_source` | selection |  | Fonte: swisstopo: mantenuta aggiornata dall'aggiornamento mensile. Manuale: mai archiviata da esso. |
| `l10n_ch_valid_from` | date |  | Valido dal |
| `l10n_ch_valid_to` | date |  | Valido fino al |
| `l10n_ch_zip6` | char |  | NPA6: Numero postale e cifra supplementare, p. es. 8000-00. |
| `l10n_ch_zip_id` | integer |  | ZIP_ID: Chiave della località presso la Posta e swisstopo; l'importazione si basa su di essa. |


### l10n_ch.municipality

Comune (Svizzera). Modulo `l10n_ch_locality`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `bfs_number` | integer | sì | Numero UST |
| `city_ids` | ⇇ `res.city` |  | Località |
| `district_id` | → `l10n_ch.district` |  | Distretto |
| `historical_code` | integer | sì | Numero storico: Chiave del comune nell'elenco ufficiale dei comuni; cambia a ogni mutazione. |
| `mutation_number` | integer |  | Numero di mutazione: Numero della mutazione dell'Ufficio federale di statistica che ha posto fine a questo comune. |
| `name` | char | sì | Nome |
| `predecessor_ids` | ⇇ `l10n_ch.municipality` |  | Predecessori |
| `run_id` | → `l10n_ch.locality.run` |  | Ultimo aggiornamento |
| `short_name` | char |  | Nome breve |
| `state_id` | → `res.country.state` |  | Cantone |
| `successor_id` | → `l10n_ch.municipality` |  | Successore: Comune che succede a questo dopo una fusione o un'altra mutazione. |
| `valid_from` | date |  | Valido dal |
| `valid_to` | date |  | Valido fino al |


### l10n_ch.district

Distretto (Svizzera). Modulo `l10n_ch_locality`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `bfs_number` | integer | sì | Numero UST |
| `historical_code` | integer | sì | Numero storico: Chiave del distretto nell'elenco ufficiale dei comuni; cambia a ogni mutazione. |
| `municipality_ids` | ⇇ `l10n_ch.municipality` |  | Comuni |
| `name` | char | sì | Nome |
| `run_id` | → `l10n_ch.locality.run` |  | Ultimo aggiornamento |
| `short_name` | char |  | Nome breve |
| `state_id` | → `res.country.state` |  | Cantone |
| `valid_from` | date |  | Valido dal |
| `valid_to` | date |  | Valido fino al |


### res.country.state

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `l10n_ch_bfs_number` | integer |  | Numero UST del cantone: Numero del cantone nell'elenco ufficiale dei comuni dell'Ufficio federale di statistica, p. es. 1 per Zurigo. |


### l10n_ch.locality.run

Aggiornamento delle località o dei comuni svizzeri. Modulo `l10n_ch_locality`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `count_archived` | integer |  | Non più valido |
| `count_created` | integer |  | Nuovi |
| `count_partners` | integer |  | Contatti corretti |
| `count_reactivated` | integer |  | Di nuovo validi |
| `count_read` | integer |  | Lette |
| `count_unchanged` | integer |  | Invariati |
| `count_updated` | integer |  | Modificati |
| `data_date` | date |  | Stato dei dati al |
| `file_hash` | char |  | SHA-256 |
| `file_name` | char |  | File |
| `file_size` | integer |  | Byte |
| `finished_at` | datetime |  | Terminato |
| `message` | text |  | Messaggio |
| `mutations_url` | char |  | Fonte delle mutazioni |
| `register` | selection | sì | Registro |
| `source_url` | char |  | Fonte |
| `started_at` | datetime | sì | Avviato |
| `state` | selection | sì | Stato |
| `trigger` | selection | sì | Attivazione |
| `unchanged_file` | boolean |  | Stesso file dell'ultima volta |
| `user_id` | → `res.users` |  | Avviato da |


### l10n_ch.bank

Voce dell'anagrafica bancaria (IID). Modulo `l10n_ch_bank_master`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `account_count` | integer |  | Numero di conti *(calcolato)* |
| `account_ids` | ⇇ `res.partner.bank` |  | Conti bancari |
| `active` | boolean |  | Attivo |
| `bic` | char |  | BIC |
| `building_number` | char |  | Numero civico |
| `changed_on` | date |  | Modificato il |
| `city` | char |  | Località |
| `concatenated` | boolean |  | Fusionata |
| `country_id` | → `res.country` |  | Paese |
| `eurosic` | boolean |  | euroSIC |
| `headquarters_id` | → `l10n_ch.bank` |  | Sede principale |
| `headquarters_iid` | integer |  | IID della sede principale |
| `iid` | integer | sì | IID: Identificazione dell'istituto (già numero di clearing), posizioni da 5 a 9 dell'IBAN. |
| `iid_code` | char |  | IID (5 cifre) |
| `iid_type` | selection |  | Tipo |
| `in_liquidation` | boolean |  | In liquidazione |
| `ip_chf` | boolean |  | Pagamenti istantanei CHF |
| `is_qr_iid` | boolean |  | QR-IID: Gli IID da 30000 a 31999 sono QR-IID: QR-IBAN solo per fatture QR con riferimento QR. |
| `lsv_chf` | boolean |  | LSV+/BDD CHF |
| `lsv_eur` | boolean |  | LSV+/BDD EUR |
| `name` | char |  | Nome |
| `qr_iid_bank_id` | → `l10n_ch.bank` |  | QR-IID di: Per un QR-IID: la banca a cui è assegnato. |
| `qr_iid_bank_iid` | integer |  | QR-IID assegnato all'IID |
| `rtgs_chf` | boolean |  | Pagamenti clienti RTGS CHF |
| `run_id` | → `l10n_ch.bank.run` |  | Ultimo aggiornamento |
| `sic` | boolean |  | SIC |
| `sic_iid` | char |  | IID SIC |
| `street` | char |  | Via |
| `successor_id` | → `l10n_ch.bank` |  | Successore |
| `successor_iid` | integer |  | IID successore |
| `valid_from` | date |  | Valido dal |
| `valid_to` | date |  | Valido fino al |
| `zip` | char |  | NPA |


### l10n_ch.bank.run

Aggiornamento dell'anagrafica bancaria. Modulo `l10n_ch_bank_master`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `count_accounts` | integer |  | Conti bancari collegati |
| `count_archived` | integer |  | Non più valido |
| `count_created` | integer |  | Nuovi |
| `count_merged` | integer |  | Fusionata |
| `count_reactivated` | integer |  | Di nuovo validi |
| `count_read` | integer |  | Lette |
| `count_unchanged` | integer |  | Invariati |
| `count_updated` | integer |  | Modificati |
| `data_date` | date |  | Stato dei dati al |
| `file_hash` | char |  | SHA-256 |
| `file_name` | char |  | File |
| `file_size` | integer |  | Byte |
| `finished_at` | datetime |  | Terminato |
| `message` | text |  | Messaggio |
| `register` | selection | sì | Registro |
| `source_url` | char |  | Fonte |
| `started_at` | datetime | sì | Avviato |
| `state` | selection | sì | Stato |
| `trigger` | selection | sì | Attivazione |
| `unchanged_file` | boolean |  | Stesso file dell'ultima volta |
| `user_id` | → `res.users` |  | Avviato da |


## Interfaccia

I modelli dell'app atrion API per client, chiavi, OAuth e limiti. Per l'uso vedi [API](../api/index.md) e [MCP](../mcp/index.md).

### atrion.api.client

atrion: client API. Modulo `atrion_api`, eredita `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `access` | selection | sì | Accesso: Sola lettura: solo operazioni che non modificano nulla, con chiavi di sola lettura. |
| `active` | boolean |  | Attivo |
| `all_mandates` | boolean |  | Tutti i mandati: Tutti i mandati, anche quelli creati in seguito (onboarding e gestione corrente). |
| `code` | char | sì | Nome breve: Da 3 a 32 caratteri: lettere minuscole, cifre e trattini, ad es. abacus-export. |
| `expires_at` | date | sì | Client valido fino al: Al massimo un anno in anticipo. In seguito il client viene disattivato e le sue chiavi eliminate. |
| `expires_soon` | boolean |  | Scade a breve *(calcolato)* |
| `expiry_reminded` | boolean |  | Scadenza ricordata |
| `key_count` | integer |  | Chiavi attive *(calcolato)* |
| `key_ids` | ⇇ `atrion.api.client.key` |  | Chiavi |
| `mandate_count` | integer |  | Numero di mandati *(calcolato)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandati: I mandati che il client può vedere. Vuoto: nessuno. |
| `oauth_client_id` | char |  | ID client OAuth *(calcolato)* |
| `oauth_client_ids` | ⇇ `atrion.oauth.client` |  | Accesso OAuth |
| `oauth_scopes` | selection | sì | Ambiti OAuth: Per cosa valgono i token ottenuti con client_credentials. |
| `purpose` | text | sì | Scopo |
| `responsible_id` | → `res.users` | sì | Responsabile API |
| `user_id` | → `res.users` | sì | Utente tecnico |


### atrion.api.client.key

atrion: chiave di un client API. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `client_id` | → `atrion.api.client` |  | Client API |
| `expiration_date` | datetime |  | Valido fino al |
| `name` | char |  | Nome |
| `scope` | char |  | Ambito |


### atrion.oauth.client

atrion: client OAuth. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo: Inattivo: nessun nuovo token. |
| `api_client_id` | → `atrion.api.client` |  | Client API |
| `client_id` | char | sì | ID client |
| `client_uri` | char |  | Sito web |
| `confidential` | boolean |  | Con segreto: Il client si autentica con un segreto (client_secret_post o client_secret_basic); senza, è un client pubblico con PKCE. |
| `grant_count` | integer |  | Connessioni *(calcolato)* |
| `grant_ids` | ⇇ `atrion.oauth.grant` |  | Consensi |
| `has_secret` | boolean |  | Segreto impostato *(calcolato)* |
| `last_used_at` | datetime |  | Ultimo token |
| `metadata_fetched_at` | datetime |  | Metadati caricati il |
| `name` | char | sì | Nome |
| `redirect_uris` | text |  | URI di reindirizzamento: Indirizzi esatti, uno per riga. |
| `registration_type` | selection | sì | Origine |
| `scopes` | selection | sì | Ambiti |
| `secret_hash` | char |  | Segreto (hash) |
| `template_id` | → `atrion.oauth.client.template` |  | Modello: Compila gli URI di reindirizzamento noti del client. |


### atrion.oauth.client.template

atrion: modello di client OAuth. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `confidential` | boolean |  | Con segreto |
| `name` | char | sì | Nome |
| `note` | text |  | Osservazione |
| `redirect_uris` | text | sì | URI di reindirizzamento: Un indirizzo per riga. |
| `scopes` | selection | sì | Ambiti |
| `sequence` | integer |  | Sequenza |


### atrion.oauth.grant

atrion: app collegata. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `apikey_id` | integer |  | Token di accesso |
| `client_id` | → `atrion.oauth.client` | sì | App |
| `expires_at` | datetime | sì | Valido fino al |
| `last_used_at` | datetime |  | Ultimo rinnovo |
| `previous_hashes` | json |  | Hash precedenti |
| `refresh_token_hash` | char |  | Hash del token di aggiornamento |
| `revoked_at` | datetime |  | Revocato il |
| `scopes` | char | sì | Ambiti |
| `state` | selection |  | Stato *(calcolato)* |
| `user_id` | → `res.users` | sì | Persona |


### atrion.oauth.code

atrion: codice di autorizzazione OAuth. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `client_id` | → `atrion.oauth.client` | sì | Client |
| `code_challenge` | char | sì | Code challenge |
| `code_hash` | char | sì | Hash del codice |
| `duration_days` | integer | sì | Durata in giorni |
| `expires_at` | datetime | sì | Scade il |
| `grant_id` | → `atrion.oauth.grant` |  | Consenso |
| `redeemed_at` | datetime |  | Riscattato il |
| `redirect_uri` | char | sì | URI di reindirizzamento |
| `scopes` | char | sì | Ambiti |
| `user_id` | → `res.users` | sì | Utente |


### atrion.rate.limit

atrion: limite di richieste. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `channel` | selection | sì | Interfaccia |
| `limit` | integer | sì | Richieste consentite |
| `name` | char | sì | Nome |
| `operation_kind` | selection | sì | Richieste |
| `subject` | selection | sì | Conteggiato per |
| `user_id` | → `res.users` |  | Solo per: Solo per questa persona o per l'utente di questo client API. Una tale regola sostituisce le regole generali per persone e client. |
| `window_seconds` | integer | sì | Finestra temporale (secondi) |


### atrion.idempotency

atrion: chiave di idempotenza. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `headers` | json |  | Intestazioni |
| `input_hash` | char | sì | Hash dell'input |
| `key` | char | sì | Chiave |
| `operation` | char | sì | Operazione |
| `response` | json |  | Risposta |
| `status_code` | integer | sì | Stato |
| `user_id` | → `res.users` | sì | Utente |
