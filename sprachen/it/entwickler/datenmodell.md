---
description: "Il modello di dati di atrion: mandati, immobili, contratti, parti, dati di base e interfaccia con tutti i campi, generato dal codice."
---

<!-- Erzeugt von scripts/gen_datenmodell.py aus docs/entwickler/datenmodell.json, bitte nicht von Hand ändern. -->

# Modello di dati

I modelli che atrion aggiunge a Odoo, con tutti i loro campi. I campi di Odoo stesso non figurano qui. Come atrion si basa su Odoo è descritto in [atrion e Odoo](aufbau.md).

## Panoramica

I riferimenti più importanti (`many2one`). Mandato è `atrion.mandate`, parte `atrion.party`, appartenenza `atrion.party.membership`, contatto `res.partner`, azienda `res.company`, amministrazione `atrion.management.unit`. Il titolare di un mandato è sempre una parte.

```mermaid
erDiagram
    Mandato }o--|| Azienda : "azienda propria"
    Mandato }o--|| Amministrazione : "amministrazione"
    Mandato }o--o| Parte : "titolare"
    Parte }o--|| Contatto : "indirizzo"
    Appartenenza }o--|| Parte : "parte"
    Appartenenza }o--|| Contatto : "membro"
    Comunicazione }o--|| Contatto : "contatto"
    Amministrazione }o--|| Azienda : "società di amministrazione"
    Immobile }o--|| Mandato : "mandato"
    Edificio }o--|| Immobile : "immobile"
    Oggetto }o--|| Immobile : "immobile"
    Oggetto }o--o| Edificio : "edificio"
    Contratto }o--|| Oggetto : "oggetto"
    Contratto }o--o| Contratto : "contratto principale"
    Conduttore }o--|| Contratto : "contratto"
    Conduttore }o--|| Parte : "parte"
    Pigione }o--|| Contratto : "contratto"
    Garanzia }o--|| Contratto : "contratto"
    Disdetta }o--|| Contratto : "contratto"
    RichiestaProtezione }o--|| Contatto : "persona"
```

**Chiavi di importazione.** Ogni modello di business eredita `atrion.import.mixin` con `import_source`, `import_internal_key` e `import_reference`. Per `res.partner` e `res.partner.bank` si chiamano `atrion_import_…`. Le tabelle qui sotto li omettono.

## Mandati

Un mandato è un immobile amministrato. Ogni mandato ha la propria azienda Odoo (`res.company`) per la contabilità.

### atrion.mandate

atrion: mandato. Modulo `atrion_accounting, atrion_api, atrion_base, atrion_contracts, atrion_documents, atrion_mandates, atrion_properties, atrion_quality, atrion_receivables`, eredita `atrion.chosen.mandates.mixin`, `atrion.contract.rent.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `atrion.team.link.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_document_count` | integer |  | Numero di documenti *(calcolato)* |
| `atrion_documents_folder_id` | → `documents.document` |  | Cartella dei documenti |
| `atrion_map_sight` | selection |  | Diritto *(calcolato)* |
| `atrion_map_user_id` | → `res.users` |  | Utente *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `bank_account_ids` | ⇄ `res.partner.bank` |  | Conti bancari: I conti della società del mandato validi oggi. *(calcolato)* |
| `building_count` | integer |  | Numero di edifici *(calcolato)* |
| `company_id` | → `res.company` | sì | Ditta |
| `contract_rent` | monetary |  | Pigione contrattuale al mese: Pigione lorda al mese dei contratti in corso oggi. *(calcolato)* |
| `contract_rent_currency_id` | → `res.currency` |  | Valuta della pigione contrattuale *(calcolato)* |
| `date_end` | date |  | Fine della gestione |
| `date_start` | date | sì | Inizio della gestione |
| `fiscal_year_end_month` | selection |  | L’esercizio termina a: Mese il cui ultimo giorno chiude l’esercizio del mandato; dicembre, salvo accordo diverso. *(calcolato)* |
| `lang` | selection | sì | Lingua |
| `lease_count` | integer |  | Numero di contratti di locazione *(calcolato)* |
| `legal_owner_contact_pick_id` | → `res.partner` |  | Oppure scegliere un contatto: Una persona o un'azienda: atrion usa la sua parte o la crea al salvataggio. *(calcolato)* |
| `legal_owner_membership_ids` | ⇇ `atrion.party.membership` |  | Membri della parte *(calcolato)* |
| `legal_owner_partner_id` | → `res.partner` |  | Indirizzo del titolare: Il contatto indirizzo della parte; è l'indirizzo dell'azienda. |
| `legal_owner_party_id` | → `atrion.party` |  | Titolare: Sempre una parte: una persona, un'azienda o una comunione. Un contatto scelto come titolare riceve la propria parte. |
| `management_company_id` | → `res.company` | sì | Amministrato da |
| `management_scope_id` | → `atrion.master.management.scope` | sì | Tipo di amministrazione |
| `management_unit_id` | → `atrion.management.unit` | sì | Amministrazione |
| `mandate_type_id` | → `atrion.master.mandate.type` | sì | Tipo di mandato |
| `number` | char | sì | Numero |
| `opened_at` | datetime |  | Aperto il |
| `opened_by_id` | → `res.users` |  | Aperto da |
| `opened_channel` | selection |  | Aperto tramite |
| `property_count` | integer |  | Numero di immobili *(calcolato)* |
| `property_ids` | ⇇ `atrion.property` |  | Immobili |
| `retention_years` | integer | sì | Conservazione (anni): Almeno 10 anni (CO art. 958f). |
| `state` | selection | sì | Stato |
| `team_ids` | ⇄ `atrion.team` |  | Team: I team che seguono questo mandato, oltre a quelli della sua amministrazione. |
| `termination_date` | date |  | Disdetto il |
| `termination_reason_id` | → `atrion.master.termination.reason` |  | Motivo della disdetta |
| `unit_count` | integer |  | Numero di oggetti *(calcolato)* |
| `vacancy_count` | integer |  | Oggetti sfitti: Oggetti sfitti oggi per un motivo che conta nel tasso di sfitto. *(calcolato)* |
| `vat_liable` | boolean |  | Assoggettato all'IVA: La contabilità del mandato è iscritta nel registro IVA, con il numero IVA della società del mandato. |
| `vat_liable_start` | date |  | Assoggettato all'IVA dal |
| `vat_option` | boolean |  | Opzione IVA: Valore predefinito per i nuovi immobili del mandato: opzione IVA dall'inizio della loro gestione. L'opzione stessa è gestita per immobile (#129). |
| `vat_period` | selection | sì | Periodo di rendiconto IVA: Con quale frequenza un mandato assoggettato presenta il rendiconto IVA. |


## Parti e appartenenze

Una parte è una persona, un'azienda o una comunione (ad esempio una comunione ereditaria). I suoi membri sono contatti con ruolo, quota e periodo.

### atrion.party

atrion: parte. Modulo `atrion_contracts, atrion_documents, atrion_mandates, atrion_parties, atrion_properties`, eredita `atrion.archive.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_document_count` | integer |  | Numero di documenti *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `community_default_role_id` | → `atrion.master.membership.role` |  | Ruolo predefinito dei membri: Ruolo che riceve un nuovo membro se non ne è indicato un altro. *(calcolato)* |
| `community_name_rule` | selection |  | Regola del nome: Come atrion forma il nome di una comunione di questo tipo dai suoi membri attuali. *(calcolato)* |
| `community_type_id` | → `atrion.master.community.type` |  | Tipo di comunione |
| `contact_count` | integer |  | Numero di contatti: Il contatto dell'indirizzo e i membri di oggi. *(calcolato)* |
| `decedent_id` | → `res.partner` |  | Persona defunta: Per una comunione ereditaria: la persona defunta di cui gestisce l'eredità. La comunione porta il suo nome. |
| `has_shares` | boolean |  | I membri hanno quote: Solo una comunione il cui tipo prevede quote ne ha; persona, ditta e tipi senza quote non mostrano la colonna Quota. *(calcolato)* |
| `lease_count` | integer |  | Numero di contratti di locazione *(calcolato)* |
| `mandate_count` | integer |  | Numero di mandati: Mandati di cui la parte è proprietaria legale. *(calcolato)* |
| `member_ids` | ⇄ `res.partner` |  | Membri attuali *(calcolato)* |
| `members_source` | char |  | I membri derivano da: Da dove vengono i membri quando non sono gestiti a mano. *(calcolato)* |
| `membership_ids` | ⇇ `atrion.party.membership` |  | Appartenenze |
| `name_manual` | boolean |  | Nome inserito a mano: La comunione ha un nome proprio, che resta quando cambiano i membri o gli indirizzi. Senza nome proprio, il nome è formato da questi. |
| `number` | char |  | Numero: Attribuito dalla sequenza atrion.party.number alla creazione della parte. |
| `ownership_ids` | ⇇ `atrion.property.ownership` |  | Proprietà |
| `partner_id` | → `res.partner` | sì | Indirizzo: Lettere e fatture vanno a questo contatto. Per una persona o una ditta è il contatto stesso. |
| `party_letter_salutation` | char |  | Formula di saluto della parte *(calcolato)* |
| `party_salutation` | char |  | Appellativo della parte *(calcolato)* |
| `party_type_code` | char |  | Codice del tipo: Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. *(calcolato)* |
| `party_type_id` | → `atrion.master.party.type` | sì | Tipo |
| `property_count` | integer |  | Numero di immobili: Immobili che la parte possiede oggi. *(calcolato)* |
| `share_bar` | html |  | Quote dei membri *(calcolato)* |
| `unit_ownership_ids` | ⇇ `atrion.unit.ownership` |  | Oggetti posseduti |


### atrion.party.membership

atrion: appartenenza a una parte. Modulo `atrion_parties`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.share.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `contact_id` | → `res.partner` | sì | Membro |
| `correction_note` | text |  | Nota di correzione |
| `date_end` | date |  | Membro fino al: Ultimo giorno di validità; vuoto finché il periodo è aperto. |
| `date_start` | date |  | Membro dal: Vuoto se nessuno sa da quando. |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | Motivo della fine |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `is_single` | boolean |  | Unico membro: La parte è una persona o un'impresa: ha un solo membro alla volta. |
| `party_has_shares` | boolean |  | La parte ha quote: Solo una comunione il cui tipo prevede quote ne ha; persona, ditta e tipi senza quote non mostrano la colonna Quota. *(calcolato)* |
| `party_id` | → `atrion.party` | sì | Parte |
| `role_id` | → `atrion.master.membership.role` | sì | Ruolo |
| `role_label` | char |  | Ruolo del membro: Il ruolo secondo il genere del membro: proprietaria, proprietario, altrimenti neutro. *(calcolato)* |
| `share` | char |  | Quota: Una frazione come nel registro fondiario, per esempio 1/3 o 50/1000; 1/1 è l'intero. |
| `share_percent` | float |  | Quota (%): La quota in percento, arrotondata. Calcolata dalla frazione. |


## Contatti

I contatti sono i `res.partner` di Odoo. atrion aggiunge campi con il prefisso `atrion_` e gestisce i canali di comunicazione in un modello proprio.

### res.partner

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_address_company_id` | → `res.partner` |  | Azienda dell'indirizzo mostrato *(calcolato)* |
| `atrion_anonymised_on` | datetime |  | Anonimizzato il: I dati personali di questo contatto sono stati cancellati definitivamente. |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_communication_ids` | ⇇ `atrion.communication` |  | Altri recapiti: Numeri di telefono, indirizzi e-mail e siti web oltre ai valori principali del contatto. |
| `atrion_contact_person_ids` | ⇇ `res.partner` |  | Persone di contatto: Persone che lavorano per questa azienda (#248). |
| `atrion_dispute_note` | text |  | Dati contestati: Ciò che la persona contesta e nessuno può verificare, o che deve essere conservato; il testo accompagna i dati ovunque siano mostrati (menzione di contestazione, art. 32 cpv. 3 LPD). |
| `atrion_duplicate_hint` | char |  | Possibili doppioni: Contatti con lo stesso nome già presenti in atrion, mostrati mentre si inserisce un nuovo contatto. *(calcolato)* |
| `atrion_has_mandate` | boolean |  | Appartiene a un mandato: Titolare giuridico di un mandato, proprietario di uno dei suoi immobili o oggetti, conduttore o garante di un contratto, o membro di una tale parte. *(calcolato)* |
| `atrion_is_party_address` | boolean |  | Indirizzo di una comunione: Il contatto indirizzo di una parte comunione; non è mai esso stesso membro. |
| `atrion_lease_count` | integer |  | Contratti del contatto: Contratti di locazione delle parti di cui il contatto è o era membro. *(calcolato)* |
| `atrion_managed` | boolean |  | Contatto atrion: Impostato da atrion quando utilizza questo contatto. Le viste di atrion, REST e MCP mostrano solo questi. |
| `atrion_membership_ids` | ⇇ `atrion.party.membership` |  | Appartenenze a parti |
| `atrion_merged_ids` | ⇇ `atrion.merged.contact` |  | Contatti uniti: Duplicati uniti in questo contatto, con le loro chiavi d'importazione. |
| `atrion_name_key` | char |  | Nome per la ricerca di duplicati |
| `atrion_notification_channel_id` | → `atrion.master.notification.channel` |  | Canale di notifica: Come lettere e comunicazioni raggiungono il contatto. |
| `atrion_party_count` | integer |  | Numero di parti: Parti di cui il contatto è oggi membro o di cui è l'indirizzo. *(calcolato)* |
| `atrion_party_id` | → `atrion.party` |  | Parte di questo indirizzo *(calcolato)* |
| `atrion_phone_formatted` | char |  | Telefono da leggere *(calcolato)* |
| `atrion_property_count` | integer |  | Numero di immobili delle sue parti: Immobili che le sue parti possiedono oggi. *(calcolato)* |
| `atrion_relation_badge` | char |  | Badge della relazione: Ad es. «sotto curatela» finché una curatela è in corso. *(calcolato)* |
| `atrion_relation_ids` | ⇄ `atrion.contact.relation` |  | Relazioni: Relazioni del contatto in entrambe le direzioni, in corso e terminate. *(calcolato)* |
| `atrion_search_key` | char |  | Chiave di ricerca: Nome breve per trovare rapidamente il contatto. |
| `atrion_self_id` | → `res.partner` |  | Nome: Il contatto stesso, affinché un elenco mostri il suo nome come link. *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_type` | selection |  | Tipo di contatto: Passa da persona a ditta e viceversa; equivale a «È un'azienda». *(calcolato)* |
| `industry_id` | → `res.partner.industry` |  | Settore/professione: Settore di un'azienda o professione di una persona; gestito nei dati di base. |
| `is_company` | boolean |  | È un'azienda: Spunta se il contatto è un'azienda, altrimenti è una persona |
| `l10n_ch_academic_title` | char |  | Titolo accademico: Per esempio Dr. o Prof. |
| `l10n_ch_address_block` | text |  | Blocco indirizzo: Blocco destinatario secondo le regole della Posta Svizzera. |
| `l10n_ch_address_block_manual` | boolean |  | Blocco indirizzo manuale: Mantieni il blocco indirizzo come inserito; non viene più generato. |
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
| `l10n_ch_zefix_pending` | boolean |  | In attesa di ZEFIX |
| `l10n_ch_zefix_status` | selection |  | Stato nel registro di commercio |
| `l10n_ch_zefix_updated_at` | datetime |  | Aggiornato da ZEFIX |
| `type` | selection |  | Tipologia indirizzo |


### atrion.communication

atrion: comunicazione. Modulo `atrion_parties, atrion_privacy`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `communication_type_code` | char |  | Codice del tipo: Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. *(calcolato)* |
| `communication_type_id` | → `atrion.master.communication.type` | sì | Tipo |
| `note` | char |  | Osservazione: Per esempio: solo la sera. |
| `partner_id` | → `res.partner` | sì | Contatto |
| `sequence` | integer |  | Sequenza |
| `value` | char | sì | Valore |


### res.partner.bank

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_date_end` | date |  | Valido fino al |
| `atrion_date_start` | date |  | Valido dal |
| `atrion_holder_address` | char |  | Indirizzo del titolare del conto: Indirizzo di un titolare del conto diverso. |
| `atrion_note` | char |  | Osservazione |
| `atrion_own_mandate_ids` | ⇄ `atrion.mandate` |  | Mandati: I mandati la cui società detiene questo conto. *(calcolato)* |
| `atrion_usage_id` | → `atrion.master.bank.usage` |  | Utilizzo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `l10n_ch_bank_id` | → `l10n_ch.bank` |  | Banca (anagrafica): La banca dell'IID nell'anagrafica bancaria di SIX, ricavata dall'IBAN. |
| `l10n_ch_bank_notice` | selection |  | Avviso sulla banca |
| `l10n_ch_bank_notice_text` | char |  | Testo dell'avviso sulla banca *(calcolato)* |
| `l10n_ch_country_entered` | boolean |  | Paese inserito: Qualcuno ha scelto un paese diverso da quello della banca o del titolare: resta. |
| `l10n_ch_iid` | integer |  | IID: Posizioni da 5 a 9 di un IBAN svizzero o del Liechtenstein. |


## Organizzazione

La società di amministrazione è l'unica `res.company` con `atrion_is_management_company`. Le amministrazioni la suddividono in unità. I team (app Autorizzazioni) seguono i mandati.

### res.company

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `account_return_periodicity` | selection | sì | Unità di ritardo: Periodicità |
| `atrion_is_management_company` | boolean |  | Società di amministrazione: L'amministrazione immobiliare stessa, a differenza delle società dei suoi mandati. |
| `atrion_mandate_id` | → `atrion.mandate` |  | Mandato: Impostato per la società di un mandato. |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `extract_bank_statement_digitalization_mode` | selection |  | Modalità digitalizzazione su estratti conto bancari |
| `extract_in_invoice_digitalization_mode` | selection |  | Modalità digitalizzazione fatture fornitore |


### atrion.management.unit

atrion: amministrazione. Modulo `atrion_base, atrion_documents, atrion_properties`, eredita `atrion.master.mixin`, `atrion.team.link.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `code` | char | sì | Codice: Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. |
| `letterhead_color` | char | sì | Colore: Colore del nome e dei titoli, ad es. #0B1F3A. |
| `letterhead_font` | selection | sì | Carattere |
| `letterhead_footer` | text |  | Piè di pagina: In fondo a ogni pagina; se vuoto, la riga del mittente. |
| `letterhead_line_color` | char | sì | Colore delle linee: Colore delle linee nelle tabelle e sopra il piè di pagina, ad es. #C3CFDB. |
| `letterhead_logo` | binary |  | Logo: Mostrato in alto nei documenti al posto del nome. |
| `letterhead_logo_base64` | text |  | Logo (base64): Il file dell'immagine (PNG, JPEG o SVG), codificato in base64; null rimuove il logo. *(calcolato)* |
| `letterhead_place` | char |  | Luogo: Davanti alla data; se vuoto, la località dell'amministrazione. |
| `letterhead_sender` | text |  | Mittente: Le righe in alto a destra nei documenti; se vuoto, l'indirizzo dell'amministrazione. |
| `letterhead_sender_line` | char |  | Riga del mittente: Una riga sopra il destinatario nella finestra dell'indirizzo; se vuoto, nome e indirizzo dell'amministrazione. |
| `letterhead_window` | selection | sì | Finestra dell'indirizzo: Lato della finestra delle buste; la SN 010130 ammette entrambi. |
| `locked` | boolean |  | Bloccato: Fornito con atrion e di sola lettura: atrion si basa sui suoi codici. *(calcolato)* |
| `management_company_id` | → `res.company` | sì | Società di amministrazione |
| `mandate_count` | integer |  | Numero di mandati *(calcolato)* |
| `name` | char | sì | Nome |
| `name_translations` | html |  | Traduzioni: Il nome in ogni lingua attiva. *(calcolato)* |
| `partner_id` | → `res.partner` |  | Indirizzo: Indirizzo e mittente delle lettere di questa amministrazione. |
| `property_count` | integer |  | Numero di immobili *(calcolato)* |
| `sequence` | integer |  | Sequenza |
| `team_ids` | ⇄ `atrion.team` |  | Team: I team che lavorano per questa amministrazione; i loro membri ne vedono i mandati. |
| `unit_count` | integer |  | Numero di oggetti *(calcolato)* |


### atrion.team

atrion: team. Modulo `atrion_base`, eredita `atrion.archive.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.team.link.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `clerk_user_ids` | ⇄ `res.users` |  | Addetto: I membri il cui ruolo svolge il lavoro quotidiano. |
| `code` | char |  | Codice: Chiave breve fissa del team, ad es. il suo numero in Rimo (``verwgebiet``). |
| `email` | char |  | E-mail |
| `management_unit_ids` | ⇄ `atrion.management.unit` |  | Amministrazioni: Il team lavora per tutti i mandati di queste amministrazioni. |
| `mandate_count` | integer |  | Numero di mandati: I mandati a cui il team è assegnato, direttamente o tramite un'amministrazione. *(calcolato)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandati: I mandati a cui il team è assegnato direttamente. |
| `member_ids` | ⇇ `atrion.team.member` |  | Membri |
| `name` | char | sì | Nome |
| `phone` | char |  | Telefono |
| `responsible_user_ids` | ⇄ `res.users` |  | Responsabile: I membri il cui ruolo risponde dei mandati del team. |
| `sequence` | integer |  | Sequenza |
| `user_ids` | ⇄ `res.users` |  | Persone |


### res.users

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_management_unit_ids` | ⇄ `atrion.management.unit` |  | Amministrazioni: Le amministrazioni a cui sono assegnati i team della persona: un atrion User ne vede i mandati. *(calcolato)* |
| `atrion_team_ids` | ⇄ `atrion.team` |  | Team: I team di cui l'utente è membro. |
| `atrion_team_member_ids` | ⇇ `atrion.team.member` |  | Team e ruoli |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |


## Patrimonio immobiliare

Un immobile appartiene a un mandato, ha edifici e si compone di oggetti. Proprietà, pigione teorica e chiavi di ripartizione sono intervalli di tempo con un inizio e una fine.

### atrion.property

atrion: immobile. Modulo `atrion_contracts, atrion_documents, atrion_properties, atrion_quality, atrion_receivables`, eredita `atrion.chosen.mandates.mixin`, `atrion.contract.rent.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `atrion.vat.option.mixin`, `l10n_ch.address.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `allocation_keys_html` | html |  | Chiavi di ripartizione *(calcolato)* |
| `analytic_account_id` | → `account.analytic.account` |  | Conto analitico: Creato con l'immobile nel piano «Immobili» della società del mandato; codice e nome seguono l'immobile. |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_document_count` | integer |  | Numero di documenti *(calcolato)* |
| `atrion_documents_folder_id` | → `documents.document` |  | Cartella dei documenti |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `before_end` | json |  | Prima della fine: Ciò che è terminato con l'immobile, per ripristinarlo quando la fine viene annullata. |
| `building_count` | integer |  | Numero di edifici *(calcolato)* |
| `building_ids` | ⇇ `atrion.building` |  | Edifici |
| `canton_id` | → `res.country.state` |  | Cantone |
| `city` | char | sì | Località |
| `city_id` | → `res.city` |  | Località ufficiale: La località ufficiale dell'NPA. |
| `company_id` | → `res.company` |  | Ditta |
| `condominium_house_html` | html |  | Vista dell'immobile *(calcolato)* |
| `condominium_unit_ids` | ⇇ `atrion.unit` |  | Unità PPP: Gli oggetti attivi, dal piano più alto verso il basso. *(calcolato)* |
| `contract_rent` | monetary |  | Pigione contrattuale al mese: Pigione lorda al mese dei contratti in corso oggi. *(calcolato)* |
| `contract_rent_currency_id` | → `res.currency` |  | Valuta della pigione contrattuale *(calcolato)* |
| `country_id` | → `res.country` | sì | Paese |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `date_end` | date |  | Fine della gestione |
| `date_start` | date | sì | Inizio della gestione |
| `egrid` | char |  | EGRID: Identificatore federale del fondo: CH e 12 cifre. |
| `end_reason` | text |  | Motivo della fine: Perché la gestione dell'immobile termina. |
| `is_condominium` | boolean |  | Proprietà per piani (PPP): Il mandato è di tipo PPP: gli oggetti hanno propri proprietari. *(calcolato)* |
| `l10n_ch_bfs_number` | integer |  | Numero UST *(calcolato)* |
| `l10n_ch_house_number_suffix` | char |  | Complemento del numero civico: Per esempio a in 12a. |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Comune: Comune dell'indirizzo, secondo l'elenco ufficiale delle località. |
| `lease_count` | integer |  | Numero di contratti di locazione *(calcolato)* |
| `lease_notice_dates` | char |  | Scadenze di disdetta usuali: Giorni dell’anno per i quali si disdice in questo luogo, p. es. 31.3., 30.9.; proposti per i nuovi contratti al posto delle scadenze del tipo di contratto. |
| `mandate_id` | → `atrion.mandate` | sì | Mandato |
| `mandate_number` | char |  | Numero del mandato *(calcolato)* |
| `market_value` | monetary |  | Valore venale |
| `mortgage_ids` | ⇇ `atrion.property.mortgage` |  | Ipoteche |
| `mortgage_total` | monetary |  | Ipoteche oggi: Somma delle ipoteche in corso oggi. *(calcolato)* |
| `name` | char | sì | Nome: Proposto da via e numero se vuoto. |
| `note` | html |  | Descrizione |
| `number` | char | sì | Numero: Unico in tutta l'istanza; proposto dalla sequenza se vuoto. |
| `number_sort` | integer |  | Numero (per l'ordinamento) |
| `owner_count` | integer |  | Proprietari oggi: Numero di parti proprietarie dell'immobile oggi. *(calcolato)* |
| `owner_count_label` | char |  | Proprietari oggi (testo) *(calcolato)* |
| `owner_differs` | boolean |  | Proprietari diversi dal titolare: I proprietari di oggi non sono solo il titolare del mandato. Solo un'indicazione: è ammesso, p. es. quando un erede ha venduto una quota. *(calcolato)* |
| `owner_differs_hint` | html |  | Nota sui proprietari *(calcolato)* |
| `owner_share` | float |  | Proprietà oggi (%): Somma delle quote dei proprietari di oggi, in %. *(calcolato)* |
| `owner_share_label` | char |  | Di proprietà oggi (testo) *(calcolato)* |
| `ownership_bar` | html |  | Quote oggi *(calcolato)* |
| `ownership_form_hint` | char |  | Nota forma di proprietà *(calcolato)* |
| `ownership_form_id` | → `atrion.master.ownership.form` |  | Forma di proprietà: Come nel registro fondiario. Proposta dalle parti proprietarie oggi: una parte proprietà esclusiva, più parti comproprietà, una comunione ereditaria o una società semplice proprietà comune, un mandato PPP proprietà per piani. La modifichi se il registro fondiario dice altro. |
| `ownership_form_manual` | boolean |  | Forma di proprietà impostata a mano |
| `ownership_hint` | char |  | Nota sulla proprietà *(calcolato)* |
| `ownership_ids` | ⇇ `atrion.property.ownership` |  | Proprietà |
| `ownership_incomplete` | boolean |  | Proprietà incompleta: I proprietari di oggi detengono meno del 100 %. *(calcolato)* |
| `property_type_id` | → `atrion.master.property.type` | sì | Tipo di immobile |
| `state` | selection | sì | Stato |
| `state_id` | → `res.country.state` |  | Stato |
| `street_name` | char | sì | Via |
| `street_number` | char |  | Numero civico |
| `target_rent_count` | integer |  | Oggetti con pigione teorica *(calcolato)* |
| `tax_value` | monetary |  | Valore fiscale |
| `unit_count` | integer |  | Numero di oggetti *(calcolato)* |
| `unit_ids` | ⇇ `atrion.unit` |  | Oggetti |
| `units_without_owner` | integer |  | Oggetti senza proprietario *(calcolato)* |
| `vacancy_count` | integer |  | Oggetti sfitti: Oggetti sfitti oggi per un motivo che conta nel tasso di sfitto. *(calcolato)* |
| `value_quota_deviates` | boolean |  | Le quote di valore non sommano a 1000 ‰: Le quote di valore degli oggetti attivi non sommano a 1000 ‰. *(calcolato)* |
| `value_quota_label` | char |  | Quote di valore *(calcolato)* |
| `value_quota_total` | float |  | Somma delle quote di valore (‰) *(calcolato)* |
| `vat_option` | boolean |  | Opzione IVA: Opzione IVA oggi, secondo il periodo sotto. *(calcolato)* |
| `vat_option_art22` | boolean |  | Opzione effettiva (art. 22 LIVA): Le pigioni sono imposte con un'opzione effettiva secondo l'art. 22 LIVA («echt optiert» in Rimo R5). |
| `vat_option_end` | date |  | Opzione IVA fino al |
| `vat_option_full` | boolean |  | Opzione per tutto l'immobile (100 %): L'opzione copre tutti gli oggetti: la quota d'imposta precedente dell'immobile è del 100 % («optiert100» in Rimo R5). |
| `vat_option_start` | date |  | Opzione IVA dal |
| `zip` | char | sì | NPA |


### atrion.building

atrion: edificio. Modulo `atrion_documents, atrion_properties, atrion_quality`, eredita `atrion.archive.mixin`, `atrion.chosen.mandates.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `l10n_ch.address.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_document_count` | integer |  | Numero di documenti *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `city` | char | sì | Località |
| `city_id` | → `res.city` |  | Località ufficiale: La località ufficiale dell'NPA. |
| `company_id` | → `res.company` |  | Ditta |
| `country_id` | → `res.country` | sì | Paese |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `egid` | integer |  | EGID: Identificatore federale dell'edificio (REA): da 1 a 999 999 999. |
| `floors_above` | integer |  | Piani fuori terra |
| `floors_below` | integer |  | Piani interrati |
| `group` | char |  | Gruppo: Complesso o blocco a cui appartiene l'edificio, p. es. «Überbauung Seepark». |
| `gwr_checked_at` | datetime |  | Verificato nel REA |
| `insurance_value` | monetary |  | Valore assicurativo |
| `insurance_value_date` | date |  | Valore assicurativo al |
| `l10n_ch_bfs_number` | integer |  | Numero UST *(calcolato)* |
| `l10n_ch_house_number_suffix` | char |  | Complemento del numero civico: Per esempio a in 12a. |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Comune: Comune dell'indirizzo, secondo l'elenco ufficiale delle località. |
| `mandate_id` | → `atrion.mandate` |  | Mandato *(calcolato)* |
| `name` | char | sì | Nome: Proposto da via e numero se vuoto. |
| `note` | text |  | Osservazione: Interna; mai nel contratto né in una lettera. |
| `property_id` | → `atrion.property` | sì | Immobile |
| `property_number` | char |  | Numero dell'immobile: Unico in tutta l'istanza; proposto dalla sequenza se vuoto. *(calcolato)* |
| `property_state` | selection |  | Stato dell'immobile *(calcolato)* |
| `state_id` | → `res.country.state` |  | Cantone |
| `street_name` | char | sì | Via |
| `street_number` | char |  | Numero civico |
| `unit_count` | integer |  | Numero di oggetti *(calcolato)* |
| `unit_ids` | ⇇ `atrion.unit` |  | Oggetti |
| `volume_m3` | float |  | Volume (m³) |
| `year_built` | integer |  | Anno di costruzione |
| `year_renovated` | integer |  | Anno di ristrutturazione |
| `zip` | char | sì | NPA |


### atrion.unit

atrion: oggetto. Modulo `atrion_contracts, atrion_documents, atrion_properties, atrion_quality`, eredita `atrion.archive.mixin`, `atrion.chosen.mandates.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `admin_number` | char |  | Numero amministrativo d'abitazione |
| `allocation_keys_html` | html |  | Chiavi di ripartizione *(calcolato)* |
| `ancillary_room_ids` | ⇇ `atrion.unit.ancillary.room` |  | Locali accessori: Locali che i conduttori usano da soli, ad es. la cantina K 05. |
| `area_m2` | float |  | Superficie (m²): Superficie locabile. |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_document_count` | integer |  | Numero di documenti *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `building_id` | → `atrion.building` |  | Edificio: Obbligatorio tranne per oggetti esterni, p. es. un posteggio esterno. |
| `building_name` | char |  | Nome dell'edificio: Proposto da via e numero se vuoto. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `end_reason` | char |  | Motivo della fine: Perché l'oggetto è terminato, indicato all'archiviazione. |
| `equipment_ids` | ⇄ `atrion.master.equipment` |  | Dotazione: Che cosa ha l'oggetto, ad es. lavastoviglie, balcone, parquet. |
| `ewid` | integer |  | EWID: Identificatore federale dell'abitazione (REA) nell'EGID dell'edificio: da 1 a 999. |
| `external_number_ids` | ⇇ `atrion.unit.external.number` |  | Numeri esterni |
| `first_target_charges` | monetary |  | Acconto spese accessorie: Acconto mensile per riscaldamento e spese accessorie. *(calcolato)* |
| `first_target_needed` | boolean |  | Prima pigione teorica necessaria *(calcolato)* |
| `first_target_net` | monetary |  | Pigione netta teorica: Pigione netta mensile alla quale l'oggetto va locato. *(calcolato)* |
| `first_target_rent` | json |  | Prima pigione teorica *(calcolato)* |
| `first_target_start` | date |  | Pigione teorica dal *(calcolato)* |
| `first_vacancy_start` | date |  | Inizio del primo sfitto: Conservato quando un'altra occupazione sostituisce il primo sfitto, per ripristinarlo se questa si sposta. |
| `fit_out_standard_id` | → `atrion.master.fit.out.standard` |  | Standard di finitura: Come è rifinito l'oggetto, ad es. superiore. |
| `floor_id` | → `atrion.master.floor` |  | Piano |
| `full_number` | char |  | Numero completo: Numero d'immobile e d'oggetto, p. es. 12/101. |
| `is_condominium` | boolean |  | Proprietà per piani (PPP): Il mandato è di tipo PPP: gli oggetti hanno propri proprietari. *(calcolato)* |
| `key_override_ids` | ⇇ `atrion.unit.key.override` |  | Chiavi sovrascritte |
| `lease_charges` | monetary |  | Spese accessorie del contratto: Spese accessorie al mese, in acconto e a forfait. *(calcolato)* |
| `lease_count` | integer |  | Numero di contratti di locazione *(calcolato)* |
| `lease_date_end` | date |  | Affittato fino al *(calcolato)* |
| `lease_date_start` | date |  | Affittato dal *(calcolato)* |
| `lease_gross` | monetary |  | Pigione lorda del contratto: Pigione netta e spese accessorie al mese. *(calcolato)* |
| `lease_id` | → `atrion.lease` |  | Contratto di locazione oggi *(calcolato)* |
| `lease_ids` | ⇇ `atrion.lease` |  | Contratti di locazione |
| `lease_name` | char |  | Designazione nel contratto: Predefinito: il nome. |
| `lease_net` | monetary |  | Pigione netta del contratto: Pigione netta al mese, sconti dedotti. *(calcolato)* |
| `lease_note` | text |  | Nota per il contratto |
| `lease_rent_difference` | monetary |  | Scarto dalla pigione teorica: Pigione netta meno pigione netta teorica; vuoto se manca una delle due. *(calcolato)* |
| `lease_rent_id` | → `atrion.lease.rent` |  | Pigione attuale del contratto *(calcolato)* |
| `lease_sequence` | integer |  | Ultimo numero di contratto: Numero progressivo dell’ultimo contratto dell’oggetto; un numero non è mai assegnato due volte. |
| `lease_tenant_id` | → `atrion.party` |  | Conduttore attuale *(calcolato)* |
| `mandate_id` | → `atrion.mandate` |  | Mandato *(calcolato)* |
| `name` | char | sì | Nome: Proposto da tipo, locali, piano e posizione, p. es. «Appartamento di 3.5 locali, 2° piano sinistra». |
| `note` | text |  | Osservazione: Interna; mai nel contratto né in una lettera. |
| `number` | char | sì | Numero: Unico nell'immobile; vuoto, il prossimo numero libero. |
| `number_sort` | integer |  | Numero (per l'ordinamento) |
| `occupancy_count` | integer |  | Numero di occupazioni *(calcolato)* |
| `occupancy_id` | → `atrion.occupancy` |  | Occupazione oggi *(calcolato)* |
| `occupancy_ids` | ⇇ `atrion.occupancy` |  | Occupazione |
| `occupancy_state` | selection |  | Stato: Derivato solo dall'occupazione, mai impostato a mano; aggiornato ogni notte. |
| `oto_id` | char |  | OTO-ID: Identificativo della presa in fibra: il numero esterno in corso del tipo «Fibra ottica (OTO)». |
| `owner_address` | char |  | Indirizzo del proprietario *(calcolato)* |
| `owner_ids` | ⇇ `atrion.unit.ownership` |  | Proprietari |
| `owner_occupied_label` | char |  | Utilizzo: Se il proprietario abita nell'oggetto, altrimenti lo stato attuale dell'oggetto. *(calcolato)* |
| `owner_since` | date |  | Proprietario dal *(calcolato)* |
| `owner_today_ids` | ⇄ `atrion.party` |  | Proprietari oggi *(calcolato)* |
| `owner_today_label` | char |  | Proprietario/a: Le parti che possiedono l'oggetto oggi. *(calcolato)* |
| `physical_number` | char |  | Numero fisico d'abitazione |
| `position` | char |  | Posizione: Sinistra, centro, destra, ... |
| `predecessor_ids` | ⇄ `atrion.unit` |  | Sostituisce: Oggetti che questo sostituisce: uniti in esso o divisi da essi. |
| `property_id` | → `atrion.property` | sì | Immobile |
| `property_number` | char |  | Numero dell'immobile: Unico in tutta l'istanza; proposto dalla sequenza se vuoto. *(calcolato)* |
| `property_state` | selection |  | Stato dell'immobile *(calcolato)* |
| `room_height` | float |  | Altezza locale (m) |
| `rooms` | float |  | Locali |
| `shared_facility_ids` | ⇄ `atrion.master.shared.facility` |  | Uso comune: Locali e superfici che i conduttori condividono con altri, ad es. la lavanderia. |
| `successor_ids` | ⇄ `atrion.unit` |  | Oggetti successivi: Oggetti che sostituiscono questo quando è stato unito a un altro o diviso. Secondo la regola dell'Ufficio federale di statistica (UST), un'abitazione unita o divisa riceve un nuovo EWID nel REA e quello vecchio non viene riassegnato; lo stesso vale per il numero amministrativo. |
| `target_charges` | monetary |  | Spese accessorie: Spese accessorie al mese, in acconto e a forfait. *(calcolato)* |
| `target_gross` | monetary |  | Pigione lorda: Pigione netta e spese accessorie al mese. *(calcolato)* |
| `target_net` | monetary |  | Pigione netta: Pigione netta al mese, sconti dedotti. *(calcolato)* |
| `target_net_per_m2_year` | monetary |  | Netto al m² e anno: Pigione netta annua divisa per la superficie dell'oggetto; vuoto senza superficie. *(calcolato)* |
| `target_rent_html` | html |  | Pigione oggi *(calcolato)* |
| `target_rent_id` | → `atrion.unit.target.rent` |  | Pigione teorica oggi *(calcolato)* |
| `target_rent_ids` | ⇇ `atrion.unit.target.rent` |  | Pigioni teoriche |
| `target_rent_start` | date |  | Valido dal *(calcolato)* |
| `unit_ref` | char |  | Riferimento dell'oggetto: Il numero completo; la ricerca accetta 12/101, 12-101 e 12 101. *(calcolato)* |
| `unit_type_has_ewid` | boolean |  | Il tipo d'oggetto ha un EWID: Un'abitazione del Registro federale degli edifici e delle abitazioni (REA). *(calcolato)* |
| `unit_type_id` | → `atrion.master.unit.type` | sì | Tipo d'oggetto |
| `unit_type_outdoor` | boolean |  | Oggetto esterno: Non in un edificio, ad esempio un posteggio esterno. *(calcolato)* |
| `usage_id` | → `atrion.master.unit.usage` | sì | Utilizzo |
| `vacancy_reason_id` | → `atrion.master.vacancy.reason` |  | Motivo dello sfitto: Motivo dello sfitto oggi; alla creazione il motivo del primo sfitto (predefinito «sfitto», «prima locazione» per una nuova costruzione). *(calcolato)* |
| `vacant_since` | date |  | Sfitto dal *(calcolato)* |
| `value_quota` | float |  | Quota di valore (‰): Quota di proprietà per piani, in per mille. |


### atrion.property.ownership

atrion: proprietà di un immobile. Modulo `atrion_properties`, eredita `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.share.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `correction_note` | text |  | Nota di correzione |
| `date_end` | date |  | Proprietario fino al: Ultimo giorno di validità; vuoto finché il periodo è aperto. |
| `date_start` | date | sì | Proprietario dal |
| `default_owner` | boolean |  | Ripreso dal mandato: Il titolare del mandato, ripreso alla creazione dell'immobile. Finché l'immobile è in bozza, il primo proprietario aggiunto lo sostituisce. |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | Motivo della fine: Vendita, successione, ... |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `is_lessor` | boolean |  | Locatore: Locatore nei contratti di locazione dell'immobile. |
| `mandate_id` | → `atrion.mandate` |  | Mandato *(calcolato)* |
| `note` | char |  | Osservazione |
| `party_id` | → `atrion.party` | sì | Proprietario/a: Una persona, una ditta o una comunione. |
| `property_id` | → `atrion.property` | sì | Immobile |
| `share` | char | sì | Quota: Una frazione come nel registro fondiario, per esempio 1/3 o 50/1000; 1/1 è l'intero. |
| `share_percent` | float |  | Quota (%): La quota in percento, arrotondata. Calcolata dalla frazione. |


### atrion.unit.ownership

atrion: proprietario di un oggetto PPP. Modulo `atrion_properties`, eredita `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.share.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `correction_note` | text |  | Nota di correzione |
| `date_end` | date |  | Proprietario fino al: Ultimo giorno di validità; vuoto finché il periodo è aperto. |
| `date_start` | date | sì | Proprietario dal |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | Motivo della fine: Vendita, successione, ... |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `note` | char |  | Osservazione |
| `owner_occupied` | boolean |  | Ci abita: Il proprietario abita nell'oggetto. |
| `party_id` | → `atrion.party` | sì | Proprietario/a: Una persona, una ditta o una comunione, p. es. una coppia sposata. |
| `property_id` | → `atrion.property` |  | Immobile |
| `share` | char | sì | Quota: Una frazione come nel registro fondiario, per esempio 1/3 o 50/1000; 1/1 è l'intero. |
| `share_percent` | float |  | Quota (%): La quota in percento, arrotondata. Calcolata dalla frazione. |
| `unit_id` | → `atrion.unit` | sì | Oggetto |


### atrion.unit.target.rent

atrion: pigione teorica di un oggetto. Modulo `atrion_properties`, eredita `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.rent.mixin`, `atrion.time.slice.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `charges` | monetary |  | Spese accessorie: Spese accessorie al mese, in acconto e a forfait. |
| `company_id` | → `res.company` |  | Ditta |
| `correction_note` | text |  | Nota di correzione |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `date_end` | date |  | Valido fino al: Ultimo giorno di validità; vuoto finché il periodo è aperto. |
| `date_start` | date | sì | Valido dal |
| `gross` | monetary |  | Pigione lorda: Pigione netta e spese accessorie al mese. |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `line_ids` | ⇇ `atrion.unit.target.rent.line` |  | Componenti |
| `mandate_id` | → `atrion.mandate` |  | Mandato |
| `net` | monetary |  | Pigione netta: Pigione netta al mese, sconti dedotti. |
| `net_per_m2_year` | monetary |  | Netto al m² e anno: Pigione netta annua divisa per la superficie dell'oggetto; vuoto senza superficie. *(calcolato)* |
| `note` | char |  | Osservazione |
| `property_id` | → `atrion.property` |  | Immobile |
| `unit_id` | → `atrion.unit` | sì | Oggetto |


### atrion.unit.target.rent.line

atrion: componente di una pigione teorica. Modulo `atrion_properties`, eredita `atrion.rent.line.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `amount` | monetary | sì | Importo al mese: CHF al mese, mai negativo: uno sconto viene dedotto dalla sua componente. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `component_id` | → `atrion.master.rent.component` | sì | Componente |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `rent_id` | → `atrion.unit.target.rent` | sì | Pigione teorica |
| `sequence` | integer |  | Sequenza |


### atrion.unit.ancillary.room

atrion: locale accessorio di un oggetto. Modulo `atrion_properties`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `area_m2` | float |  | Superficie (m²) |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `number` | char |  | Numero: Numero del locale, ad es. K 05. |
| `property_id` | → `atrion.property` |  | Immobile *(calcolato)* |
| `room_type_id` | → `atrion.master.ancillary.room.type` | sì | Tipo |
| `room_unit_id` | → `atrion.unit` |  | Oggetto del locale: Quando il locale è esso stesso un oggetto, ad es. una cantina del tipo locale accessorio. |
| `sequence` | integer |  | Sequenza |
| `unit_id` | → `atrion.unit` | sì | Oggetto |


### atrion.unit.external.number

atrion: numero esterno di un oggetto. Modulo `atrion_properties`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `date_end` | date |  | Fino al: Vuoto finché il numero è valido. |
| `date_start` | date |  | Dal: Vuoto se nessuno sa da quando. |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `kind_id` | → `atrion.master.external.number.kind` | sì | Tipo |
| `number` | char | sì | Numero |
| `provider_id` | → `atrion.party` |  | Fornitore: Chi ha assegnato il numero, ad es. la ditta di lettura. |
| `unit_id` | → `atrion.unit` | sì | Oggetto |


### atrion.unit.key.override

atrion: sovrascrittura di una chiave di ripartizione di un oggetto. Modulo `atrion_properties`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `date_end` | date |  | Fino al: Vuoto finché vale la sovrascrittura; dopo vale di nuovo il predefinito. |
| `date_start` | date | sì | Dal |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `key_id` | → `atrion.master.allocation.key` | sì | Chiave |
| `note` | char |  | Motivo: Perché il valore differisce dal predefinito. |
| `unit_id` | → `atrion.unit` | sì | Oggetto |
| `value` | float | sì | Valore |


### atrion.property.mortgage

atrion: ipoteca di un immobile. Modulo `atrion_properties`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `amount` | monetary | sì | Importo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `collateral` | char |  | Pegno immobiliare: Cartella ipotecaria o altra garanzia nel registro fondiario, ad es. cartella ipotecaria registrale CHF 2’000’000, 1° grado. |
| `company_id` | → `res.company` |  | Ditta |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `date_end` | date |  | Fino al: Fine della durata; vuoto per un’ipoteca senza durata fissa. |
| `date_start` | date | sì | Dal |
| `interest_rate` | float |  | Tasso d’interesse (%): Tasso annuo in percento, ad es. 1.85; per un’ipoteca SARON il margine. |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `lender_id` | → `atrion.party` | sì | Mutuante: Chi presta il denaro, di solito una banca. |
| `mortgage_type_id` | → `atrion.master.mortgage.type` | sì | Tipo |
| `note` | char |  | Osservazione |
| `notice_months` | integer |  | Termine di disdetta (mesi): Per un’ipoteca senza durata fissa, ad es. 3 o 6. |
| `property_id` | → `atrion.property` | sì | Immobile |


## Contratti di locazione

Un contratto vale per un solo oggetto; `main_lease_id` collega per esempio un posteggio all'appartamento. Conduttore, pigione, garanzia locativa, fideiussione e disdetta sono modelli propri con la propria cronologia. `atrion.occupancy` e `atrion.rent.roll` sono viste del database: mostrano ciò che risulta da contratti e oggetti e non si possono scrivere.

### atrion.lease

atrion: contratto di locazione. Modulo `atrion_contracts, atrion_documents, atrion_lease_forms, atrion_receivables`, eredita `atrion.chosen.mandates.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `atrion.vat.option.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `activated` | boolean |  | È stato attivato: Anche dopo la fine e nell'archivio; una bozza archiviata come tale non è mai decorsa. |
| `active` | boolean |  | Attivo |
| `agreements` | html |  | Accordi particolari |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_document_count` | integer |  | Numero di documenti *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `correspondence_address` | text |  | Indirizzo per le lettere *(calcolato)* |
| `correspondence_contact_for_id` | → `atrion.party` |  | Contatto per le lettere valido per: Il conduttore per il quale è stato scelto il contatto: un conduttore successivo non lo riprende. |
| `correspondence_contact_id` | → `res.partner` |  | Contatto per le lettere |
| `correspondence_to` | selection | sì | Lettere a: L'indirizzo dell'immobile vale dall'inizio alla fine del contratto. |
| `covered_by_deposit_ids` | ⇄ `atrion.lease.deposit` |  | Coperto dalle garanzie |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `current_lessor_id` | → `atrion.party` |  | Locatore attuale: Proprietario dell'immobile che affitta oggi, ad es. dopo una vendita. *(calcolato)* |
| `date_end` | date |  | Fine della locazione: L'ultimo giorno appena è noto: da una disdetta, oppure la fine della gestione. |
| `date_fixed_end` | date |  | A tempo determinato fino al: Vuoto: a tempo indeterminato. |
| `date_signed` | date |  | Data del contratto: Quando il contratto è stato firmato. |
| `date_start` | date | sì | Inizio della locazione |
| `deposit_ids` | ⇇ `atrion.lease.deposit` |  | Garanzie locative |
| `deposit_to_release` | boolean |  | Garanzia da liberare *(calcolato)* |
| `family_home` | boolean |  | Abitazione familiare: Abitazione di una famiglia: una disdetta richiede il consenso di entrambi i coniugi o partner ed è notificata a ciascuno (art. 266m e 266n CO). |
| `furnished_room` | boolean |  | Camera ammobiliata: Una camera ammobiliata locata separatamente: bastano due settimane di preavviso (art. 266e CO). |
| `guarantee_ids` | ⇇ `atrion.lease.guarantee` |  | Fideiussioni |
| `handed_over` | boolean |  | Gestione consegnata: Il contratto è passato alla prossima amministrazione con l'immobile: non è stato disdetto. |
| `index_clause` | boolean |  | Contratto indicizzato: La pigione segue l'indice nazionale dei prezzi al consumo (art. 269b CO). |
| `index_clause_below` | boolean |  | Può scendere sotto la prima pigione |
| `index_clause_flat_rates` | boolean |  | I forfait seguono l'indice |
| `index_clause_interval` | integer |  | Mesi tra due adeguamenti |
| `index_clause_max_rent` | monetary |  | Pigione netta massima: Al mese; 0: nessuna concordata. |
| `index_clause_month` | integer |  | Adeguamento nel mese: Da 1 a 12; 0: in qualsiasi mese. |
| `index_clause_notice` | integer |  | Preavviso di adeguamento |
| `index_clause_notice_unit` | selection |  | Preavviso in |
| `index_clause_share` | float |  | Rincaro considerato (%): Quanta parte di una variazione dell'indice segue la pigione; 100: tutta. |
| `index_clause_threshold` | float |  | Soglia in punti: L'indice deve variare di tanto prima che la pigione sia adeguata. |
| `initial_form_checksum` | char |  | Somma di controllo del modulo compilato: Indica se il contratto corrisponde ancora al modulo. |
| `initial_form_document_id` | → `documents.document` |  | Modulo archiviato *(calcolato)* |
| `initial_form_first_letting` | boolean |  | Prima locazione: L'oggetto non è mai stato locato: non c'è una pigione precedente. |
| `initial_form_handed_over_id` | → `documents.document` |  | Modulo consegnato: Anche un modulo archiviato in seguito deve essere consegnato. |
| `initial_form_handed_over_on` | date |  | Consegnato il: Giorno in cui i conduttori hanno ricevuto il modulo ufficiale: al più tardi alla consegna dell'oggetto. |
| `initial_form_improvements` | boolean |  | Aumento per migliorie: La pigione aumenta per migliorie di valore. |
| `initial_form_increase_reason` | text |  | Motivo dell'aumento: Obbligatorio se la pigione iniziale è più alta della precedente, e per una prima locazione. Nella lingua del modulo. |
| `initial_form_late` | boolean |  | Consegnato troppo tardi *(calcolato)* |
| `initial_form_previous_advance` | monetary |  | Acconti spese accessorie precedenti |
| `initial_form_previous_cost_level` | date |  | Livello dei costi della pigione precedente: Gli aumenti dei costi sono compensati fino a questo giorno. |
| `initial_form_previous_flat` | monetary |  | Spese accessorie precedenti forfettarie |
| `initial_form_previous_index_id` | → `l10n_ch.price.index` |  | Indice dei prezzi della pigione precedente |
| `initial_form_previous_lease_id` | → `atrion.lease` |  | Contratto di locazione precedente: Il contratto di locazione dell'oggetto prima di questo; il modulo ne riprende l'ultima pigione. *(calcolato)* |
| `initial_form_previous_net` | monetary |  | Pigione netta precedente |
| `initial_form_previous_rate` | float |  | Tasso di riferimento della pigione precedente (%) |
| `initial_form_previous_since` | date |  | Pigione precedente dal |
| `initial_form_previous_until` | date |  | Pigione precedente fino al |
| `initial_form_reason` | selection |  | Perché da verificare *(calcolato)* |
| `initial_form_reservations` | text |  | Riserve: Per aumenti futuri, dal contratto precedente o dall'ultimo adeguamento. |
| `initial_form_state` | selection |  | Modulo ufficiale: Modulo ufficiale per la pigione iniziale (art. 270 cpv. 2 CO). Superato: il contratto non è più come indicato sul modulo archiviato, per esempio la pigione, l'inizio o un conduttore. *(calcolato)* |
| `initial_form_subsidies` | selection |  | Contributi per migliorie: Solo se la pigione aumenta per migliorie di valore: se sono stati ricevuti contributi pubblici. |
| `invoice_address` | text |  | Indirizzo per le fatture *(calcolato)* |
| `invoice_contact_for_id` | → `atrion.party` |  | Contatto per le fatture valido per: Il conduttore per il quale è stato scelto il contatto: un conduttore successivo non lo riprende. |
| `invoice_contact_id` | → `res.partner` |  | Contatto per le fatture |
| `invoice_to` | selection | sì | Fatture a: Indirizzo del conduttore: il suo indirizzo di fatturazione, altrimenti quello delle lettere. |
| `joint_liability` | boolean |  | Responsabilità solidale: I membri di una comunità, ad es. una coppia, rispondono ciascuno dell'intera pigione. |
| `lease_type_code` | char |  | Codice del tipo di contratto: Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. *(calcolato)* |
| `lease_type_id` | → `atrion.master.lease.type` | sì | Tipo di contratto: Senza indicazione, proposto in base al tipo e all’uso dell’oggetto. |
| `lessor_id` | → `atrion.party` |  | Locatore: Proprietario dell’immobile che è locatore all’inizio della locazione. *(calcolato)* |
| `main_lease_id` | → `atrion.lease` |  | Contratto principale: Il contratto a cui questo appartiene, ad es. quello dell’appartamento per un posteggio. |
| `mandate_id` | → `atrion.mandate` |  | Mandato |
| `min_end_landlord` | date |  | Fine minima per il locatore: Durata minima: il locatore può terminare il contratto al più presto in questo giorno. |
| `min_end_tenant` | date |  | Fine minima per il conduttore: Durata minima: il conduttore può terminare il contratto al più presto in questo giorno. |
| `needs_successor` | boolean |  | Disdetto, senza successore *(calcolato)* |
| `note` | text |  | Osservazione |
| `notice_dates` | char |  | Scadenze di disdetta: Giorni dell’anno per i quali si può disdire, ad es. 31.3., 30.6., 30.9.; vuoto: ogni fine mese. |
| `notice_months` | integer |  | Termine di disdetta (mesi): Proposto dal tipo di contratto. |
| `notice_weeks` | integer |  | Termine di disdetta (settimane): Al posto dei mesi, ad es. per un posteggio. |
| `number` | char |  | Numero: Numero dell’oggetto e numero progressivo, ad es. 12/101-3 per il terzo contratto. Mai assegnato due volte; resta se il numero dell’oggetto cambia. |
| `occupancy_ids` | ⇇ `atrion.occupancy` |  | Occupazione |
| `option_count` | integer |  | Quante volte |
| `option_date` | date |  | Proroga dal: Il giorno a partire dal quale l'opzione proroga il contratto. |
| `option_kind` | selection |  | Opzione di proroga |
| `option_months` | integer |  | Proroga di (mesi) |
| `option_until` | date |  | Da esercitare entro il: L'ultimo giorno in cui il conduttore può esercitare l'opzione. |
| `persons` | integer |  | Numero di persone |
| `previous_tenant_number` | char |  | Numero conduttore precedente: Numero del conduttore nel vecchio sistema, solo per la ricerca. |
| `property_id` | → `atrion.property` |  | Immobile |
| `purpose` | char |  | Scopo d’uso |
| `rent_ids` | ⇇ `atrion.lease.rent` |  | Pigioni |
| `rent_step_warning` | text |  | Pigioni convenute in anticipo: Perché gli aumenti convenuti in anticipo non sarebbero validi (art. 269c CO). *(calcolato)* |
| `room_ids` | ⇇ `atrion.lease.room` |  | Locali accessori a uso esclusivo |
| `secondary_lease_ids` | ⇇ `atrion.lease` |  | Contratti collegati |
| `separately_terminable` | boolean |  | Disdicibile separatamente: Se questo contratto collegato può finire senza quello principale. |
| `several_liable` | boolean |  | Più responsabili: Il conduttore ha più membri responsabili in solido, oppure c'è una fideiussione. *(calcolato)* |
| `shared_facility_ids` | ⇄ `atrion.master.shared.facility` |  | A uso comune |
| `state` | selection | sì | Stato |
| `status` | selection |  | Stato odierno: Lo stato con la disdetta: disdetto dalla disdetta all'ultimo giorno. |
| `successor_id` | → `atrion.lease` |  | Successore: Il prossimo contratto dell'oggetto dopo la fine di questo, anche in bozza. *(calcolato)* |
| `tenancy_ids` | ⇇ `atrion.lease.tenancy` |  | Conduttori |
| `tenant_id` | → `atrion.party` |  | Conduttore: Il conduttore di oggi; prima dell’inizio il primo, dopo la fine l’ultimo. *(calcolato)* |
| `tenant_membership_ids` | ⇄ `atrion.party.membership` |  | Membri: Chi fa parte del conduttore oggi, prima dell'inizio del contratto al primo giorno. *(calcolato)* |
| `tenant_type_code` | char |  | Tipo del conduttore: Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. *(calcolato)* |
| `tenant_uid` | char |  | IDI del conduttore: Numero d'identificazione delle imprese (IDI), CHE-123.456.789. Conservato nell'identificativo CH_EN. *(calcolato)* |
| `termination_hint` | text |  | Avviso sui contratti collegati: Quale contratto collegato continua da solo dopo una disdetta. *(calcolato)* |
| `termination_id` | → `atrion.lease.termination` |  | Disdetta: La disdetta in vigore; vuoto se non c’è o se è ritirata. *(calcolato)* |
| `termination_ids` | ⇇ `atrion.lease.termination` |  | Disdette |
| `unit_address_proposed` | boolean |  | Indirizzo dell'immobile proposto: Il conduttore abita nell'immobile dall'inizio del contratto, ma le lettere vanno altrove. *(calcolato)* |
| `unit_id` | → `atrion.unit` | sì | Oggetto |
| `unit_name` | char |  | Designazione dell’oggetto |
| `unit_note` | text |  | Nota sull’oggetto |
| `vat_option` | boolean |  | Opzione IVA: Opzione IVA oggi: il contratto è in corso ed esso e il suo immobile sono optati. *(calcolato)* |
| `vat_option_end` | date |  | Opzione IVA fino al |
| `vat_option_possible` | boolean |  | Opzione IVA possibile *(calcolato)* |
| `vat_option_start` | date |  | Opzione IVA dal: Proposto dall'immobile: l'inizio del contratto, se quel giorno l'immobile è optato per l'IVA. Non per le locazioni abitative. |


### atrion.lease.tenancy

atrion: conduttore di un contratto. Modulo `atrion_contracts`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `correction_note` | text |  | Nota di correzione |
| `date_end` | date |  | Conduttore fino al: Ultimo giorno di validità; vuoto finché il periodo è aperto. |
| `date_start` | date | sì | Conduttore dal |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `is_first` | boolean |  | Primo conduttore *(calcolato)* |
| `lease_id` | → `atrion.lease` | sì | Contratto di locazione |
| `party_id` | → `atrion.party` | sì | Conduttore: Una persona, un’azienda o una comunità, ad es. una coppia. |
| `reason` | char |  | Motivo: Perché il contratto è passato a questo conduttore, ad es. separazione. |


### atrion.lease.rent

atrion: pigione di un contratto. Modulo `atrion_contracts`, eredita `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.lease.rent.basis.mixin`, `atrion.public.id.mixin`, `atrion.rent.mixin`, `atrion.time.slice.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo: Non attiva: prevista per un giorno dopo la fine del contratto. |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `charges` | monetary |  | Spese accessorie: Spese accessorie al mese, in acconto e a forfait. |
| `company_id` | → `res.company` |  | Ditta |
| `correction_note` | text |  | Nota di correzione |
| `cost_date` | date |  | Livello dei costi: Fino a questo giorno la pigione copre gli aumenti dei costi. |
| `cost_date_possible` | date |  | Livello dei costi possibile |
| `cost_ids` | ⇇ `atrion.lease.rent.cost` |  | Spese accessorie indicate nel contratto |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `date_end` | date |  | Valido fino al: Ultimo giorno di validità; vuoto finché il periodo è aperto. |
| `date_start` | date | sì | Valido dal |
| `due_label` | char |  | Scadenza *(calcolato)* |
| `due_months` | char |  | Dovuta nei mesi: P. es. 1, 4, 7, 10; vuoto: ogni mese. |
| `gross` | monetary |  | Pigione lorda: Pigione netta e spese accessorie al mese. |
| `has_reservation` | boolean |  | Con riserva |
| `index_base_month` | date |  | Base dell'indice: Il mese il cui indice è di 100 punti. |
| `index_base_month_possible` | date |  | Base dell'indice possibile |
| `index_label` | char |  | Indice dei prezzi al consumo *(calcolato)* |
| `index_label_possible` | char |  | Indice dei prezzi possibile *(calcolato)* |
| `index_month` | date |  | Mese dell'indice: Mese dell'indice dei prezzi su cui si fonda la pigione. |
| `index_month_possible` | date |  | Mese dell'indice possibile |
| `index_value` | float |  | Stato dell'indice |
| `index_value_possible` | float |  | Stato dell'indice possibile |
| `is_contested` | boolean |  | Contestata: Il conduttore contesta questa pigione. |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `is_proposal` | boolean |  | Proposta: Ripresa dalla pigione teorica dell'oggetto, non ancora verificata. |
| `is_step` | boolean |  | Convenuto in anticipo: Uno scaglione di una pigione scalare fissato dal contratto stesso (art. 269c CO). |
| `lease_id` | → `atrion.lease` | sì | Contratto di locazione |
| `lease_state` | selection |  | Stato del contratto *(calcolato)* |
| `line_ids` | ⇇ `atrion.lease.rent.line` |  | Componenti |
| `mandate_id` | → `atrion.mandate` |  | Mandato |
| `net` | monetary |  | Pigione netta: Pigione netta al mese, sconti dedotti. |
| `net_before_personal` | monetary |  | Pigione netta prima dello sconto personale: Base di un adeguamento, e pigione netta se subentra un altro conduttore. *(calcolato)* |
| `net_per_m2_year` | monetary |  | Netto al m² e anno: Pigione netta annua divisa per la superficie dell'oggetto; vuoto senza superficie. *(calcolato)* |
| `note` | char |  | Osservazione |
| `property_id` | → `atrion.property` |  | Immobile |
| `reason` | selection | sì | Motivo |
| `reference_rate` | float |  | Tasso di riferimento (%): Tasso ipotecario di riferimento su cui si fonda la pigione. |
| `reference_rate_possible` | float |  | Tasso di riferimento possibile (%): Solo se diverso da quello su cui si fonda la pigione. |
| `reservation` | text |  | Riserva: Ciò che il locatore si riserva, in franchi o in percento della pigione (art. 18 OLAL). |
| `reservation_notice` | text |  | Riserva del locatore: Dove sarebbe possibile più di quanto la pigione sfrutta. *(calcolato)* |
| `state` | selection | sì | Stato |
| `step_warning` | text |  | Pigioni convenute in anticipo: Perché gli aumenti convenuti in anticipo non sarebbero validi (art. 269c CO). *(calcolato)* |
| `target_difference` | monetary |  | Differenza dalla pigione teorica: Pigione netta meno quella della pigione teorica all'inizio del contratto; solo per la prima pigione. *(calcolato)* |
| `unit_id` | → `atrion.unit` |  | Oggetto |


### atrion.lease.rent.line

atrion: componente della pigione di un contratto. Modulo `atrion_contracts`, eredita `atrion.rent.line.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `amount` | monetary | sì | Importo al mese: CHF al mese, mai negativo: uno sconto viene dedotto dalla sua componente. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `component_id` | → `atrion.master.rent.component` | sì | Componente |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `rent_id` | → `atrion.lease.rent` | sì | Pigione |
| `sequence` | integer |  | Sequenza |


### atrion.lease.rent.cost

atrion: spesa accessoria indicata in un contratto. Modulo `atrion_contracts`, eredita `atrion.rent.part.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `amount` | monetary |  | Importo al mese: Di un forfait, se il contratto ne indica uno per ogni spesa. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `billing` | selection | sì | Fatturazione: In acconto con conteggio annuale, o a forfait. |
| `company_id` | → `res.company` |  | Ditta |
| `cost_id` | → `atrion.master.ancillary.cost` | sì | Spesa accessoria |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `rent_id` | → `atrion.lease.rent` | sì | Pigione |
| `sequence` | integer |  | Sequenza |


### atrion.lease.deposit

atrion: garanzia di un contratto di locazione. Modulo `atrion_contracts`, eredita `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.never.delete.mixin`, `atrion.public.id.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `account_number` | char |  | IBAN o conto |
| `active` | boolean |  | Attivo |
| `amount_agreed` | monetary | sì | Importo concordato: Per le abitazioni al massimo tre pigioni lorde dei contratti coperti; le quote sociali di una cooperativa non contano. |
| `amount_landlord` | monetary |  | Al locatore |
| `amount_paid` | monetary |  | Importo prestato |
| `amount_tenant` | monetary |  | Al conduttore |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `covered_lease_ids` | ⇄ `atrion.lease` |  | Copre anche: Contratti collegati a questo che la garanzia copre anche, ad es. quello del posteggio. |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `date_paid` | date |  | Prestata il: Giorno dell'ultimo versamento o della garanzia; vuoto se nessuno lo conosce. |
| `date_released` | date |  | Garanzia liberata il |
| `deposit_type` | selection | sì | Tipo: Denaro o cartevalori vanno depositati presso una banca su un conto o deposito intestato al conduttore (art. 257e cpv. 1 CO), anche una garanzia in contanti. |
| `has_linked_leases` | boolean |  | Ha contratti collegati *(calcolato)* |
| `institution_id` | → `atrion.party` |  | Banca o assicurazione |
| `lease_id` | → `atrion.lease` | sì | Contratto di locazione |
| `lease_state` | selection |  | Stato del contratto *(calcolato)* |
| `mandate_id` | → `atrion.mandate` |  | Mandato |
| `note` | text |  | Osservazione |
| `outstanding` | boolean |  | Garanzia in sospeso: Il contratto è in corso o sta per iniziare e la garanzia non è interamente prestata. *(calcolato)* |
| `over_limit` | boolean |  | Oltre il massimo *(calcolato)* |
| `over_limit_reason` | text |  | Motivo del superamento del massimo |
| `policy_number` | char |  | Numero di polizza o di garanzia |
| `property_id` | → `atrion.property` |  | Immobile |
| `state` | selection |  | Stato |
| `tenant_id` | → `atrion.party` |  | Conduttore: Il conduttore di oggi; prima dell’inizio il primo, dopo la fine l’ultimo. *(calcolato)* |
| `to_release` | boolean |  | Garanzia da liberare: Il contratto è terminato e quanto prestato non è ancora liberato. Le quote sociali sono rimborsate secondo lo statuto della cooperativa. *(calcolato)* |
| `unit_id` | → `atrion.unit` |  | Oggetto *(calcolato)* |


### atrion.lease.guarantee

atrion: fideiussione di un contratto. Modulo `atrion_contracts`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `amount` | monetary |  | Importo: Importo massimo garantito dal fideiussore; 0 se non è stato concordato alcun importo. |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `correction_note` | text |  | Nota di correzione |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `date_end` | date |  | Valido fino al: Ultimo giorno di validità; vuoto finché il periodo è aperto. |
| `date_start` | date | sì | Valido dal |
| `end_reason_id` | → `atrion.master.guarantee.end.reason` |  | Motivo della fine |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `is_ended` | boolean |  | Terminato: Il suo ultimo giorno è passato. *(calcolato)* |
| `lease_id` | → `atrion.lease` | sì | Contratto di locazione |
| `note` | char |  | Osservazione |
| `party_id` | → `atrion.party` | sì | Fideiussore: La persona, l'azienda o la comunità che garantisce per il conduttore; non il conduttore. |


### atrion.lease.termination

atrion: disdetta di un contratto. Modulo `atrion_contracts`, eredita `atrion.import.mixin`, `atrion.never.delete.mixin`, `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `address_ids` | ⇄ `res.partner` |  | Nuovi indirizzi |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `date_earliest` | date |  | Prossima scadenza ordinaria: Primo giorno possibile secondo il termine, le scadenze di disdetta e la durata minima. |
| `date_end` | date | sì | Disdetto per il: Ultimo giorno del contratto. |
| `date_received` | date |  | Ricevuta il: Giorno di ricezione della disdetta; il termine decorre da esso. Di comune accordo: il giorno dell’accordo. |
| `date_received_partner` | date |  | Ricevuta dal partner il: Abitazione familiare: il locatore notifica la disdetta separatamente al coniuge o partner (art. 266n CO). |
| `date_returned` | date |  | Oggetto riconsegnato il |
| `date_sent` | date |  | Inviata il |
| `date_withdrawn` | date |  | Ritirata il |
| `justification` | char |  | Motivazione |
| `kind` | selection | sì | Tipo |
| `lease_id` | → `atrion.lease` | sì | Contratto di locazione |
| `official_form` | selection |  | Modulo ufficiale utilizzato: Il locatore disdice abitazioni e locali commerciali con il modulo del Cantone, altrimenti la disdetta è nulla (art. 266l e 266o CO). |
| `partner_consent` | selection |  | Consenso del partner: Abitazione familiare: il conduttore disdice solo con il consenso esplicito del coniuge o partner (art. 266m CO). |
| `reason_id` | → `atrion.master.lease.termination.reason` | sì | Motivo della disdetta |
| `terminated_by` | selection | sì | Disdetto da |
| `withdrawal_reason` | char |  | Motivo del ritiro |


### atrion.lease.room

atrion: locale accessorio in un contratto. Modulo `atrion_contracts`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `area_m2` | float |  | Superficie (m²) |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `lease_id` | → `atrion.lease` | sì | Contratto di locazione |
| `number` | char |  | Numero: Numero del locale, ad es. K 05. |
| `room_type_id` | → `atrion.master.ancillary.room.type` | sì | Tipo |
| `sequence` | integer |  | Sequenza |


### atrion.lease.deadline

atrion: scadenza di un contratto. Modulo `atrion_contracts`, eredita `atrion.chosen.mandates.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `date` | date |  | Data |
| `is_repeated` | boolean |  | Già detto da un'altra riga |
| `kind` | selection |  | Tipo (per parte) |
| `lease_id` | → `atrion.lease` |  | Contratto di locazione |
| `mandate_id` | → `atrion.mandate` |  | Mandato |
| `property_id` | → `atrion.property` |  | Immobile |
| `shown_kind` | selection |  | Tipo |
| `tenant_id` | → `atrion.party` |  | Conduttore: Il conduttore di oggi; prima dell’inizio il primo, dopo la fine l’ultimo. *(calcolato)* |
| `unit_id` | → `atrion.unit` |  | Oggetto |


### atrion.occupancy

atrion: occupazione di un oggetto. Modulo `atrion_contracts, atrion_properties`, eredita `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `available_from` | date |  | Libero dal: Da quando l'oggetto può essere affittato, per la commercializzazione. |
| `company_id` | → `res.company` |  | Ditta |
| `counts_vacant` | boolean |  | Conta come sfitto: Conta nel tasso di sfitto. *(calcolato)* |
| `date_end` | date |  | Valido fino al: Ultimo giorno di validità; vuoto finché il periodo è aperto. |
| `date_start` | date | sì | Valido dal |
| `duration_days` | integer |  | Durata (giorni): Giorni fino a oggi o fino alla fine. *(calcolato)* |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `kind` | selection | sì | Tipo: Che cosa occupa l'oggetto: nulla (sfitto) o un contratto di locazione. |
| `lease_id` | → `atrion.lease` |  | Contratto di locazione |
| `mandate_id` | → `atrion.mandate` |  | Mandato *(calcolato)* |
| `note` | char |  | Osservazione |
| `origin` | selection | sì | Origine: Come è nata l'occupazione. |
| `planned_end` | date |  | Previsto fino al: Sfitto temporaneo, p. es. ristrutturazione fino al 30 giugno. |
| `property_id` | → `atrion.property` |  | Immobile |
| `unit_id` | → `atrion.unit` | sì | Oggetto |
| `vacancy_reason_id` | → `atrion.master.vacancy.reason` |  | Motivo dello sfitto |


### atrion.rent.roll

atrion: specchietto locativo. Modulo `atrion_contracts`, eredita `atrion.chosen.mandates.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `area_m2` | float |  | Superficie (m²) |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `charges` | monetary |  | Spese accessorie |
| `company_id` | → `res.company` |  | Ditta |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `date_end` | date |  | Disdetto per il |
| `date_start` | date |  | Inizio della locazione |
| `day` | date |  | Giorno di riferimento |
| `difference` | monetary |  | Scarto dalla pigione teorica: Pigione netta meno pigione netta teorica; vuoto se manca una delle due. |
| `gross` | monetary |  | Pigione lorda |
| `lease_id` | → `atrion.lease` |  | Contratto di locazione |
| `mandate_id` | → `atrion.mandate` |  | Mandato |
| `net` | monetary |  | Pigione netta |
| `net_per_m2_year` | monetary |  | Netto al m² e anno |
| `number` | char |  | Numero dell'oggetto |
| `number_sort` | integer |  | Numero (per l'ordinamento) |
| `property_id` | → `atrion.property` |  | Immobile |
| `reason_is_state` | boolean |  | Il motivo dice la stessa cosa dello stato *(calcolato)* |
| `reference_rate` | float |  | Tasso di riferimento (%) |
| `rent_id` | → `atrion.lease.rent` |  | Pigione |
| `rooms` | float |  | Locali |
| `state` | selection |  | Stato |
| `target_net` | monetary |  | Pigione netta teorica |
| `target_rent_id` | → `atrion.unit.target.rent` |  | Pigione teorica |
| `tenant_id` | → `atrion.party` |  | Conduttore |
| `tenant_since` | date |  | Conduttore dal |
| `unit_id` | → `atrion.unit` |  | Oggetto |
| `unit_type_id` | → `atrion.master.unit.type` |  | Tipo d'oggetto |
| `vacancy_reason_id` | → `atrion.master.vacancy.reason` |  | Motivo dello sfitto |
| `vacant_since` | date |  | Sfitto dal |


## Moduli cantonali

I moduli ufficiali per la pigione iniziale e le regole che dicono dove sono obbligatori: per Cantone, distretto o comune e per utilizzo, con un inizio e una fine.

### atrion.lease.form

atrion: modulo cantonale per la pigione iniziale. Modulo `atrion_lease_forms`, eredita `atrion.master.locked.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `approved_on` | date |  | Approvato il: Giorno in cui il Cantone ha approvato il modulo proprio di atrion; prima non viene utilizzato. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `canton_id` | → `res.country.state` | sì | Cantone |
| `checksum` | char | sì | SHA-256: Del file ufficiale; un altro non viene usato. |
| `code` | char | sì | Codice: Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. |
| `delivery` | selection | sì | Fornitura: Se il file è fornito con atrion, deve essere messo sul server finché il Cantone non acconsente, oppure è un modulo proprio di atrion che il Cantone deve approvare. |
| `file_name` | char | sì | Nome del file |
| `file_state` | selection |  | File su questo server *(calcolato)* |
| `language` | selection | sì | Lingua |
| `layout` | char | sì | Layout: Quale punto del PDF riceve quale valore; cambia solo con i campi del modulo. |
| `locked` | boolean |  | Bloccato: Fornito con atrion e di sola lettura: atrion si basa sui suoi codici. *(calcolato)* |
| `name` | char | sì | Nome |
| `name_translations` | html |  | Traduzioni: Il nome in ogni lingua attiva. *(calcolato)* |
| `sequence` | integer |  | Sequenza |
| `source_url` | char | sì | Origine |
| `valid_from` | date | sì | Valido dal: Per i contratti firmati da questo giorno. |
| `valid_to` | date |  | Valido fino al: Ultimo giorno della firma; vuoto finché non c'è una versione più recente. |
| `version` | char | sì | Versione: Come la indica il modulo o il Cantone. |


### atrion.lease.form.duty

atrion: obbligo del modulo per la pigione iniziale. Modulo `atrion_lease_forms`, eredita `atrion.master.locked.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `canton_id` | → `res.country.state` | sì | Cantone |
| `code` | char | sì | Codice: Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. |
| `district_bfs` | integer |  | Distretto (numero UST): Vuoto: tutti i distretti. |
| `district_id` | → `l10n_ch.district` |  | Distretto *(calcolato)* |
| `form_state` | selection |  | Modulo oggi *(calcolato)* |
| `locked` | boolean |  | Bloccato: Fornito con atrion e di sola lettura: atrion si basa sui suoi codici. *(calcolato)* |
| `municipality_bfs` | integer |  | Comune (numero UST): Vuoto: tutti i Comuni. |
| `municipality_id` | → `l10n_ch.municipality` |  | Comune *(calcolato)* |
| `name` | char | sì | Nome |
| `name_translations` | html |  | Traduzioni: Il nome in ogni lingua attiva. *(calcolato)* |
| `rooms_from` | integer |  | Locali da: I mezzi locali non contano: 3.5 locali sono 3. |
| `rooms_to` | integer |  | Locali a |
| `sequence` | integer |  | Sequenza |
| `source` | char | sì | Fonte giuridica |
| `source_url` | char | sì | Origine |
| `usage_id` | → `atrion.master.unit.usage` | sì | Utilizzo |
| `valid_from` | date |  | Firmato dal: Primo giorno della firma; vuoto: prima dell'inizio dell'elenco di atrion. |
| `valid_to` | date |  | Firmato fino al: Ultimo giorno della firma; vuoto: finché il Cantone non lo cambia. |
| `yearly` | boolean |  | Deciso ogni anno |


## Documenti

I file stessi si trovano in `documents.document` di Odoo. atrion aggiunge il tipo di documento, il legame con i record, i documenti richiesti e mancanti, i modelli con le versioni approvate e gli allegati.

### atrion.document.type

atrion: tipo di documento. Modulo `atrion_documents, atrion_inbox`, eredita `atrion.master.locked.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `allow_building` | boolean |  | Edificio |
| `allow_lease` | boolean |  | Contratto di locazione |
| `allow_mandate` | boolean |  | Mandato |
| `allow_party` | boolean |  | Parte |
| `allow_property` | boolean |  | Immobile |
| `allow_unit` | boolean |  | Oggetto |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `code` | char | sì | Codice: Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. |
| `has_validity` | boolean |  | Ha una validità: I documenti di questo tipo hanno di solito una scadenza, p. es. un contratto o una polizza. |
| `locked` | boolean |  | Bloccato: Fornito con atrion e di sola lettura: atrion si basa sui suoi codici. *(calcolato)* |
| `name` | char | sì | Nome |
| `name_translations` | html |  | Traduzioni: Il nome in ogni lingua attiva. *(calcolato)* |
| `needs_level` | selection |  | Richiede: Il record presso cui un documento in arrivo deve essere archiviato, ad es. una disdetta presso un oggetto; vuoto: qualsiasi record. |
| `needs_party` | boolean |  | Richiede una parte: Ad es. una disdetta, ma non una polizza assicurativa. |
| `retention_years` | integer | sì | Conservazione (anni): Anni interi di conservazione di un documento dopo la sua data, la sua validità e la sua archiviazione; vale la durata del mandato se è più lunga. 0: conservato per sempre. |
| `sequence` | integer |  | Sequenza |


### atrion.document.link

atrion: record a cui appartiene un documento. Modulo `atrion_documents`, eredita `atrion.history.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `document_id` | → `documents.document` | sì | Documento |
| `name` | char |  | Nome *(calcolato)* |
| `res_id` | many2one_reference | sì | Record |
| `res_model` | char | sì | Modello |


### atrion.document.target

atrion: documento richiesto. Modulo `atrion_documents`, eredita `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `document_type_id` | → `atrion.document.type` | sì | Tipo di documento |
| `has_validity` | boolean |  | Ha una validità: I documenti di questo tipo hanno di solito una scadenza, p. es. un contratto o una polizza. *(calcolato)* |
| `kind` | selection | sì | Tipo di record |
| `notice_days` | integer | sì | Preavviso (giorni): Quanti giorni prima della fine della validità atrion chiede il documento successivo. |
| `sequence` | integer |  | Sequenza |


### atrion.document.gap

atrion: documento mancante. Modulo `atrion_documents`, eredita `atrion.chosen.mandates.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `deadline` | date |  | Termine |
| `document_id` | → `documents.document` |  | Ultimo documento |
| `document_type_id` | → `atrion.document.type` |  | Tipo di documento |
| `kind` | selection |  | Tipo di record |
| `mandate_id` | → `atrion.mandate` |  | Mandato |
| `property_id` | → `atrion.property` |  | Immobile |
| `record_name` | char |  | Record *(calcolato)* |
| `requestee_id` | → `res.partner` |  | Richiesto a |
| `res_id` | integer |  | ID del record |
| `state` | selection |  | Stato |
| `target_id` | → `atrion.document.target` |  | Documento richiesto |
| `valid_until` | date |  | Valido fino al |


### atrion.document.template

atrion: modello di documento. Modulo `atrion_documents`, eredita `atrion.archive.mixin`, `atrion.document.template.content`, `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `body_de` | html |  | Testo (tedesco): HTML. Un segnaposto è <span class="o_atrion_placeholder" data-oe-expression="KEY"></span>, una sezione mostrata solo se KEY ha un valore o è vero è <div class="o_atrion_section" data-oe-expression="KEY">…</div>; le chiavi vengono da document_template.placeholders. |
| `body_en` | html |  | Testo (inglese): Come il testo tedesco; se è vuoto, vale quello tedesco. |
| `body_fr` | html |  | Testo (francese): Come il testo tedesco; se è vuoto, vale quello tedesco. |
| `body_it` | html |  | Testo (italiano): Come il testo tedesco; se è vuoto, vale quello tedesco. |
| `document_type_id` | → `atrion.document.type` | sì | Tipo di documento |
| `enclosure_ids` | ⇄ `atrion.document.enclosure` |  | Allegati: File PDF che seguono il testo, ad es. le condizioni generali; il testo li cita con il segnaposto document.enclosures. |
| `layout` | selection | sì | Layout |
| `lease_type_ids` | ⇄ `atrion.master.lease.type` |  | Per i tipi di contratto: I contratti per cui il modello è proposto; vuoto: tutti. |
| `model` | selection | sì | Modello per: Il tipo di record con cui si compila il modello; determina i segnaposto. |
| `name` | char | sì | Nome |
| `released_version_id` | → `atrion.document.template.version` |  | In uso *(calcolato)* |
| `state` | selection | sì | Stato |
| `subject_de` | char |  | Oggetto (tedesco): Titolo del documento; se manca, il nome. |
| `subject_en` | char |  | Oggetto (inglese): Titolo del documento; se manca, il nome. |
| `subject_fr` | char |  | Oggetto (francese): Titolo del documento; se manca, il nome. |
| `subject_it` | char |  | Oggetto (italiano): Titolo del documento; se manca, il nome. |
| `version` | integer | sì | Versione: Numero del testo di lavoro; una modifica dopo il rilascio inizia il successivo. |
| `version_ids` | ⇇ `atrion.document.template.version` |  | Versioni rilasciate |


### atrion.document.template.version

atrion: versione rilasciata di un modello di documento. Modulo `atrion_documents`, eredita `atrion.document.template.content`, `atrion.history.mixin`, `atrion.never.delete.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `body_de` | html |  | Testo (tedesco): HTML. Un segnaposto è <span class="o_atrion_placeholder" data-oe-expression="KEY"></span>, una sezione mostrata solo se KEY ha un valore o è vero è <div class="o_atrion_section" data-oe-expression="KEY">…</div>; le chiavi vengono da document_template.placeholders. |
| `body_en` | html |  | Testo (inglese): Come il testo tedesco; se è vuoto, vale quello tedesco. |
| `body_fr` | html |  | Testo (francese): Come il testo tedesco; se è vuoto, vale quello tedesco. |
| `body_it` | html |  | Testo (italiano): Come il testo tedesco; se è vuoto, vale quello tedesco. |
| `document_type_id` | → `atrion.document.type` | sì | Tipo di documento |
| `enclosure_ids` | ⇄ `atrion.document.enclosure` |  | Allegati: File PDF che seguono il testo, ad es. le condizioni generali; il testo li cita con il segnaposto document.enclosures. |
| `layout` | selection | sì | Layout |
| `model` | selection | sì | Modello per: Il tipo di record con cui si compila il modello; determina i segnaposto. |
| `name` | char | sì | Nome |
| `number` | integer | sì | Versione |
| `subject_de` | char |  | Oggetto (tedesco): Titolo del documento; se manca, il nome. |
| `subject_en` | char |  | Oggetto (inglese): Titolo del documento; se manca, il nome. |
| `subject_fr` | char |  | Oggetto (francese): Titolo del documento; se manca, il nome. |
| `subject_it` | char |  | Oggetto (italiano): Titolo del documento; se manca, il nome. |
| `template_id` | → `atrion.document.template` | sì | Modello |


### atrion.document.enclosure

atrion: allegato dei documenti generati. Modulo `atrion_documents`, eredita `atrion.archive.mixin`, `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `edition` | char | sì | Edizione: Anno o data dell'edizione, ad es. 2026. |
| `file` | binary | sì | File (PDF) |
| `in_use` | boolean |  | In uso: Un modello rilasciato lo usa: non cambia più. *(calcolato)* |
| `language` | selection |  | Lingua: Solo per i testi in questa lingua; vuoto: per tutti. |
| `name` | char | sì | Titolo |
| `pages` | integer |  | Pagine |
| `version_ids` | ⇄ `atrion.document.template.version` |  | Versioni rilasciate che lo usano |


## Protezione dei dati

Una richiesta di una persona interessata: informazione o cancellazione, con termine, verifica dell'identità e chiusura.

### atrion.privacy.request

atrion: domanda di una persona interessata. Modulo `atrion_privacy`, eredita `atrion.archive.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `contact_id` | → `res.partner` | sì | Persona: Il contatto che presenta la domanda, una persona o un’azienda. |
| `date_closed` | date |  | Chiuso il: Giorno in cui la risposta è stata inviata o la domanda rifiutata. |
| `date_due` | date |  | Scade il: 30 giorni dopo la ricezione; più tardi solo se la persona ne è stata informata. |
| `date_received` | date | sì | Ricevuta il |
| `document_id` | → `documents.document` |  | Informazione |
| `identity_by_id` | → `res.users` |  | Identità verificata da |
| `identity_check` | selection |  | Identità verificata tramite: Come è stato verificato che la domanda proviene dalla persona. |
| `identity_date` | date |  | Identità verificata il |
| `kind` | selection | sì | Tipo: Che cosa chiede la persona: informazione, oppure la rettifica o la cancellazione di dati. |
| `note` | text |  | Osservazione |
| `number` | char | sì | Numero |
| `refusal_reason` | text |  | Motivo del rifiuto |
| `result` | text |  | Risultato: Che cosa è stato rettificato o cancellato e che cosa resta per quale motivo. |
| `sent_by` | selection |  | Modalità d’invio |
| `state` | selection | sì | Stato |
| `user_id` | → `res.users` | sì | Responsabile: Riceve l’attività in scadenza. |


## Dati di base

Tutti gli elenchi di selezione hanno gli stessi campi di `atrion.master.mixin`. Gli elenchi bloccati (`atrion.master.locked.mixin`) sono forniti con atrion e non si possono modificare; i programmi si riferiscono ai loro valori tramite `code`.

| Modello | Descrizione | Modificabile |
|---|---|---|
| `atrion.master.allocation.key` | chiave di ripartizione | no, bloccato |
| `atrion.master.ancillary.cost` | spesa accessoria | no, bloccato |
| `atrion.master.ancillary.room.type` | tipo di locale accessorio | no, bloccato |
| `atrion.master.bank.usage` | utilizzo del conto bancario | no, bloccato |
| `atrion.master.communication.type` | tipo di comunicazione | no, bloccato |
| `atrion.master.community.type` | tipo di comunione | no, bloccato |
| `atrion.master.equipment` | dotazione di un oggetto | no, bloccato |
| `atrion.master.external.number.kind` | tipo di numero esterno | no, bloccato |
| `atrion.master.fit.out.standard` | standard di finitura | no, bloccato |
| `atrion.master.floor` | piano | no, bloccato |
| `atrion.master.guarantee.end.reason` | motivo della fine della fideiussione di un contratto | no, bloccato |
| `atrion.master.lease.termination.reason` | motivo di disdetta di un contratto | no, bloccato |
| `atrion.master.lease.type` | tipo di contratto | no, bloccato |
| `atrion.master.management.scope` | tipo di amministrazione | no, bloccato |
| `atrion.master.mandate.type` | tipo di mandato | no, bloccato |
| `atrion.master.membership.end.reason` | motivo della fine dell'appartenenza | no, bloccato |
| `atrion.master.membership.role` | ruolo nella parte | no, bloccato |
| `atrion.master.mortgage.type` | tipo di ipoteca | no, bloccato |
| `atrion.master.notification.channel` | canale di notifica | no, bloccato |
| `atrion.master.ownership.form` | forma di proprietà | no, bloccato |
| `atrion.master.party.type` | tipo di parte | no, bloccato |
| `atrion.master.property.type` | tipo di immobile | no, bloccato |
| `atrion.master.relation.end.reason` | motivo della fine di una relazione | no, bloccato |
| `atrion.master.relation.type` | tipo di relazione | no, bloccato |
| `atrion.master.rent.component` | componente della pigione | no, bloccato |
| `atrion.master.shared.facility` | uso comune | no, bloccato |
| `atrion.master.team.role` | ruolo in un team | sì |
| `atrion.master.termination.reason` | motivo della disdetta | no, bloccato |
| `atrion.master.unit.type` | tipo di oggetto | no, bloccato |
| `atrion.master.unit.usage` | utilizzo | no, bloccato |
| `atrion.master.vacancy.reason` | motivo di sfitto | no, bloccato |

Campi comuni:

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `code` | char | sì | Codice: Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. |
| `default_source` | selection |  | Predefinito da: Da dove proviene il valore di un oggetto se non è sovrascritto; senza predefinito, il valore si inserisce per oggetto. |
| `locked` | boolean |  | Bloccato: Fornito con atrion e di sola lettura: atrion si basa sui suoi codici. *(calcolato)* |
| `name` | char | sì | Nome |
| `name_translations` | html |  | Traduzioni: Il nome in ogni lingua attiva. *(calcolato)* |
| `sequence` | integer |  | Sequenza |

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

Comune (Svizzera). Modulo `l10n_ch_locality`, eredita `l10n_ch.label.mixin`.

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
| `active` | boolean |  | Attivo |
| `l10n_ch_bfs_number` | integer |  | Numero UST del cantone: Numero del cantone nell'elenco ufficiale dei comuni dell'Ufficio federale di statistica, p. es. 1 per Zurigo. |
| `l10n_ch_canton_name` | char |  | Nome del cantone: Nome del cantone nella lingua dell’utente. Vuoto fuori dalla Svizzera. *(calcolato)* |
| `l10n_ch_district_ids` | ⇇ `l10n_ch.district` |  | Distretti |
| `l10n_ch_emblem_url` | char |  | Stemma del cantone: Percorso dello stemma (SVG). Vuoto fuori dalla Svizzera e finché gli stemmi sono disattivati nelle impostazioni. *(calcolato)* |
| `l10n_ch_municipality_ids` | ⇇ `l10n_ch.municipality` |  | Comuni |


### l10n_ch.locality.run

Aggiornamento delle località o dei comuni svizzeri. Modulo `l10n_ch_locality`, eredita `l10n_ch.register.run`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `correction_pending` | boolean |  | Indirizzi non ancora corretti: Attivo finché il passaggio su tutti gli indirizzi non è terminato, così il prossimo aggiornamento lo recupera. |
| `count_addresses` | integer |  | Altri indirizzi corretti: Indirizzi di altri record oltre ai contatti (l10n_ch.address.mixin), ad esempio immobili. |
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

Voce dell'anagrafica bancaria (IID). Modulo `l10n_ch_bank_master`, eredita `l10n_ch.label.mixin`.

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

Aggiornamento dell'anagrafica bancaria. Modulo `l10n_ch_bank_master`, eredita `l10n_ch.register.run`.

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
| `source_url` | char |  | Fonte |
| `started_at` | datetime | sì | Avviato |
| `state` | selection | sì | Stato |
| `trigger` | selection | sì | Attivazione |
| `unchanged_file` | boolean |  | Stesso file dell'ultima volta |
| `user_id` | → `res.users` |  | Avviato da |


## Interfaccia

I modelli dell'app atrion API per client, chiavi, OAuth e limiti. Per l'uso vedi [API](../api/index.md) e [MCP](../mcp/index.md).

### atrion.api.client

atrion: client API. Modulo `atrion_api, atrion_privacy`, eredita `atrion.history.mixin`, `atrion.privacy.recipient.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `access` | selection | sì | Accesso: Sola lettura: solo operazioni che non modificano nulla, con token di sola lettura. |
| `active` | boolean |  | Attivo |
| `all_mandates` | boolean |  | Tutti i mandati: Tutti i mandati, anche quelli creati in seguito (onboarding e gestione corrente). |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `code` | char | sì | Nome breve: Da 3 a 32 caratteri: lettere minuscole, cifre e trattini, ad es. abacus-export. |
| `expires_at` | date | sì | Client valido fino al: Al massimo un anno in anticipo. Poi il client viene disattivato e i suoi token eliminati. |
| `expires_soon` | boolean |  | Scade a breve *(calcolato)* |
| `expiry_reminded` | boolean |  | Scadenza ricordata |
| `mandate_count` | integer |  | Numero di mandati *(calcolato)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandati: I mandati che il client può vedere. Vuoto: nessuno. |
| `oauth_client_id` | char |  | ID client OAuth *(calcolato)* |
| `oauth_client_ids` | ⇇ `atrion.oauth.client` |  | Accesso OAuth |
| `oauth_scopes` | selection | sì | Ambiti OAuth: Per cosa valgono i token ottenuti con client_credentials. |
| `purpose` | text | sì | Scopo |
| `recipient_area` | selection |  | Area invece di uno Stato: Se il destinatario si impegna solo per un’area o per nessuna. |
| `recipient_country_id` | → `res.country` |  | Trattamento dei dati in: Lo Stato in cui il destinatario tratta dati personali; l’informazione alla persona lo indica. |
| `recipient_incomplete` | boolean |  | Stato o garanzia mancante *(calcolato)* |
| `recipient_safeguard` | char |  | Garanzia all’estero: Ciò che protegge i dati fuori dalla Svizzera, ad esempio la protezione adeguata dello Stato (allegato 1 OPDa) o clausole contrattuali tipo. |
| `responsible_id` | → `res.users` | sì | Responsabile API |
| `user_id` | → `res.users` | sì | Utente tecnico |


### atrion.oauth.client

atrion: client OAuth. Modulo `atrion_api`, eredita `atrion.history.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo: Inattivo: nessun nuovo token. |
| `api_client_id` | → `atrion.api.client` |  | Client API |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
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

atrion: modello di client OAuth. Modulo `atrion_api`, eredita `atrion.history.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `confidential` | boolean |  | Con segreto |
| `name` | char | sì | Nome |
| `note` | text |  | Osservazione |
| `redirect_uris` | text | sì | URI di reindirizzamento: Un indirizzo per riga. |
| `scopes` | selection | sì | Ambiti |
| `sequence` | integer |  | Sequenza |


### atrion.oauth.grant

atrion: app collegata. Modulo `atrion_api`, eredita `atrion.history.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `apikey_id` | integer |  | Token di accesso |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `client_id` | → `atrion.oauth.client` | sì | App |
| `expires_at` | datetime | sì | Valido fino al |
| `last_used_at` | datetime |  | Ultimo rinnovo |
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


## Altri modelli

Tutti gli altri modelli, per modulo e nome: relazioni, posta in arrivo, contabilità, IA, Kai, controlli di qualità, impostazioni e modelli ausiliari dei registri.

### atrion.ai.closing

atrion: giustificativo mensile del consumo IA. Modulo `atrion_ai`, eredita `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `amount` | float |  | Importo CHF |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `cache_tokens` | integer |  | Di cui dalla cache |
| `calls` | integer |  | Chiamate |
| `customer` | char |  | Ditta |
| `errors` | integer |  | Errori |
| `input_tokens` | integer |  | Token di input |
| `line_ids` | ⇇ `atrion.ai.closing.line` |  | Consumo di token |
| `markup_percent` | float |  | Ricarico (%) |
| `month` | date | sì | Primo giorno |
| `name` | char |  | Mese *(calcolato)* |
| `output_tokens` | integer |  | Token di output |
| `pages` | integer |  | Pagine |
| `purchase_amount` | float |  | Prezzo provider CHF |


### atrion.ai.closing.line

atrion: riga di un giustificativo mensile del consumo IA. Modulo `atrion_ai`, eredita `atrion.history.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `amount` | float |  | Importo CHF |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `cache_tokens` | integer |  | Di cui dalla cache |
| `calls` | integer |  | Chiamate |
| `closing_id` | → `atrion.ai.closing` | sì | Giustificativo mensile |
| `errors` | integer |  | Errori |
| `input_tokens` | integer |  | Token di input |
| `markup_percent` | float |  | Ricarico (%) |
| `model` | char |  | Modello |
| `output_tokens` | integer |  | Token di output |
| `pages` | integer |  | Pagine |
| `provider` | char |  | Provider |
| `purchase_amount` | float |  | Prezzo provider CHF |
| `use` | char |  | Utilizzo |


### atrion.ai.price

atrion: prezzo di un modello di IA. Modulo `atrion_ai`, eredita `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `cache_read_price` | float |  | Letto dalla cache |
| `cache_write_price` | float |  | Scritto nella cache |
| `charged_cache_read` | float |  | Letto dalla cache CHF *(calcolato)* |
| `charged_cache_write` | float |  | Scritto nella cache CHF *(calcolato)* |
| `charged_input` | float |  | Input CHF *(calcolato)* |
| `charged_output` | float |  | Output CHF *(calcolato)* |
| `charged_page` | float |  | 1000 pagine CHF *(calcolato)* |
| `chf_rate` | float | sì | Cambio in CHF: Quanto costa un’unità della valuta in CHF. |
| `currency` | selection | sì | Valuta |
| `date_end` | date |  | Valido fino al *(calcolato)* |
| `date_start` | date | sì | Valido dal |
| `input_price` | float |  | Input |
| `markup_percent` | float | sì | Ricarico (%): Si aggiunge al prezzo del provider. |
| `model` | char | sì | Modello |
| `output_price` | float |  | Output |
| `page_price` | float |  | 1000 pagine: Per un modello che legge documenti e fattura per pagina. |
| `provider_id` | → `atrion.ai.provider` | sì | Provider |
| `used` | boolean |  | Utilizzato *(calcolato)* |


### atrion.ai.provider.model

atrion: modello di un provider di IA. Modulo `atrion_ai`, eredita `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `category` | selection | sì | Categoria: Dedotta dal nome; correggila se è sbagliata. |
| `listed` | boolean |  | Offerto: Il provider ha indicato il modello all'ultima verifica. |
| `name` | char | sì | Modello |
| `provider_id` | → `atrion.ai.provider` | sì | Provider |
| `reasoning` | selection |  | Accetta uno sforzo di ragionamento: Vuoto: dedotto dal nome del modello. |
| `token_parameter` | selection |  | Limite della risposta: Come l'interfaccia chiama il limite della risposta. Vuoto: dedotto dal nome del modello. atrion lo compila quando il provider accetta solo l'altro nome. |
| `web_search` | selection |  | Cerca in Internet: Vuoto: dedotto dal nome del modello. |
| `withdrawn` | boolean |  | Non più offerto: Il provider indicava il modello in precedenza, ma non all'ultimo controllo. |


### atrion.ai.reservation

atrion: chiamata IA in corso. Modulo `atrion_ai`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `use_id` | → `atrion.ai.use` | sì | Utilizzo |


### atrion.ai.secret

atrion: chiave cifrata di un provider di IA. Modulo `atrion_ai`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `encrypted_key` | char | sì | Chiave cifrata: Token Fernet (Base64 sicuro per URL). |
| `key_version` | char |  | Chiave del server: Identificativo della chiave del server con cui è stato creato il token. |
| `provider_id` | → `atrion.ai.provider` | sì | Provider |


### atrion.ai.usage

atrion: consumo di token IA. Modulo `atrion_ai`, eredita `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `cache_read_tokens` | integer |  | Token letti dalla cache: Parte dei token di input, con un prezzo proprio. |
| `cache_write_tokens` | integer |  | Token scritti nella cache: Parte dei token di input, con un prezzo proprio. |
| `called_at` | datetime | sì | Chiamato il |
| `channel` | char |  | Canale |
| `chf_rate` | float |  | Cambio in CHF |
| `client` | char |  | Client API |
| `content_removed` | boolean |  | Contenuto rimosso |
| `content_until` | datetime |  | Contenuto conservato fino al: Domanda, risposta, errore e oggetto della chiamata vengono allora svuotati; i conteggi restano. |
| `cost` | float |  | Costi CHF: Fissato al momento della chiamata, con il ricarico di quel giorno; un prezzo successivo non lo cambia. |
| `cost_state` | selection |  | Costi: Prezzo mancante: il listino non ne ha per provider, modello e giorno. |
| `day` | date |  | Giorno di fatturazione: Giorno della chiamata in Svizzera. Una chiamata registrata dopo la chiusura del suo mese conta nel prossimo mese aperto. |
| `duration_ms` | integer |  | Durata (ms) |
| `error` | text |  | Errore |
| `input_tokens` | integer |  | Token di input |
| `kind` | selection |  | Tipo: Chat: domande e risposte. Embedding: testi come vettori. Riconoscimento del testo: il testo di scansioni e foto. |
| `markup_percent` | float |  | Ricarico (%) |
| `model` | char | sì | Modello |
| `output_tokens` | integer |  | Token di output |
| `pages` | integer |  | Pagine: Pagine di documenti lette da un provider. |
| `price_id` | → `atrion.ai.price` |  | Prezzo |
| `provider_id` | → `atrion.ai.provider` | sì | Provider |
| `provider_request_id` | char |  | ID della richiesta presso il provider |
| `purchase_cost` | float |  | Prezzo provider CHF: Quanto chiede il provider, senza il ricarico. |
| `record_id` | integer |  | ID del record |
| `record_label` | char |  | Riferimento: L'oggetto della chiamata, secondo il client, p. es. un record dell'importazione. |
| `record_model` | char |  | Modello del record |
| `record_ref` | reference |  | Record *(calcolato)* |
| `request_text` | text |  | Domanda: Ciò che il client ha inviato al provider, senza chiavi, tagliato dopo 50'000 caratteri. |
| `response_text` | text |  | Risposta: Ciò che il provider ha risposto, senza chiavi, tagliato dopo 50'000 caratteri. |
| `source` | char |  | Origine: L'app o la funzione che ha chiamato il provider, p. es. importer. |
| `status` | selection | sì | Stato |
| `total_tokens` | integer |  | Token |
| `use_id` | → `atrion.ai.use` | sì | Utilizzo |
| `user_id` | → `res.users` | sì | Utente |


### atrion.ai.use

atrion: utilizzo IA. Modulo `atrion_ai`, eredita `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `by_atrion` | boolean |  | Interpellato da atrion: atrion interpella di propria iniziativa; per gli altri utilizzi la domanda la pone un client. |
| `code` | char | sì | Codice |
| `daily_limit` | integer |  | Chiamate al giorno: atrion interroga il provider al massimo questo numero di volte al giorno; 0: mai. Vale il giorno in Svizzera. |
| `daily_pages` | integer |  | Pagine al giorno: Dopo questo numero di pagine lette da un provider atrion non ne invia più in quel giorno. 0: nessun limite. |
| `daily_tokens` | integer |  | Token al giorno: Dopo questo numero di token di domande e risposte atrion non interroga più in quel giorno; le chiamate in corso terminano. 0: nessun limite. |
| `description` | text |  | Descrizione |
| `effective_model` | char |  | Modello usato *(calcolato)* |
| `effective_provider_id` | → `atrion.ai.provider` |  | Provider usato: Il provider scelto, altrimenti il primo provider attivo e raggiungibile adatto al tipo e che, per i dati personali, può riceverli. Un utilizzo in cui è atrion a interrogare ha solo quello scelto. *(calcolato)* |
| `kind` | selection | sì | Tipo: Chat: domande e risposte. Embedding: testi come vettori. Riconoscimento del testo: il testo di scansioni e foto. |
| `model` | char |  | Modello: Lascia vuoto per il modello del provider. |
| `model_choice` | boolean |  | Modelli tra cui scegliere *(calcolato)* |
| `model_id` | → `atrion.ai.provider.model` |  | Modello dall'elenco: I modelli offerti dal provider all'ultima verifica. Lascia vuoto per il modello del provider. *(calcolato)* |
| `model_placeholder` | char |  | Modello del provider *(calcolato)* |
| `name` | char | sì | Nome |
| `not_ready_reason` | selection |  | Perché non pronto *(calcolato)* |
| `personal_data` | boolean |  | Invia dati personali: Si possono scegliere solo provider che possono ricevere dati personali. |
| `provider_id` | → `atrion.ai.provider` |  | Provider |
| `provider_placeholder` | char |  | Senza provider scelto *(calcolato)* |
| `ready` | boolean |  | Pronto: Attivo, un provider scelto e raggiungibile, un modello e, dove serve, una chiave. *(calcolato)* |
| `sequence` | integer |  | Sequenza |


### atrion.ai.provider

atrion: provider di IA. Modulo `atrion_ai, atrion_privacy`, eredita `atrion.privacy.recipient.mixin`, `atrion.public.id.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `chat_model` | char |  | Modello chat |
| `chat_model_id` | → `atrion.ai.provider.model` |  | Modello di chat dall'elenco *(calcolato)* |
| `check_detail` | char |  | Risposta del provider |
| `check_error` | char |  | Esito della verifica *(calcolato)* |
| `check_problem` | char |  | Problema |
| `checked_at` | datetime |  | Verificato il |
| `embedding_dimensions` | integer |  | Dimensioni dell'embedding: Lunghezza dei vettori del modello di embedding, p. es. 1536. |
| `embedding_model` | char |  | Modello di embedding |
| `embedding_model_id` | → `atrion.ai.provider.model` |  | Modello di embedding dall'elenco *(calcolato)* |
| `image_model` | char |  | Modello di immagini: Modello che crea o legge immagini, ad es. gpt-image-2. |
| `image_model_id` | → `atrion.ai.provider.model` |  | Modello di immagini dall'elenco *(calcolato)* |
| `key_changed_at` | datetime |  | Chiave impostata il |
| `key_fingerprint` | char |  | Impronta della chiave |
| `key_hint` | char |  | La chiave termina con |
| `key_set` | boolean |  | Chiave impostata |
| `kind` | selection | sì | Tipo: Interfaccia del provider. Compatibile con OpenAI: qualsiasi servizio con l'interfaccia OpenAI (Mistral, Ollama, Qwen, server propri) a un indirizzo HTTPS pubblico. Azure Foundry: una risorsa con uno qualsiasi dei suoi modelli. |
| `model_count` | integer |  | Modelli trovati *(calcolato)* |
| `model_ids` | ⇇ `atrion.ai.provider.model` |  | Modelli del provider |
| `name` | char | sì | Nome |
| `ocr_model` | char |  | Modello OCR: Modello di Mistral che legge scansioni e foto (Document AI): mistral-ocr-latest presso Mistral, presso Azure Foundry il nome della distribuzione, ad es. mistral-document-ai-2512. |
| `ocr_model_id` | → `atrion.ai.provider.model` |  | Modello OCR dall'elenco *(calcolato)* |
| `personal_data_allowed` | boolean |  | Può ricevere dati personali: Il provider può ricevere valori dei record. Solo con un contratto di elaborazione dei dati. |
| `recipient_area` | selection |  | Area invece di uno Stato: Se il destinatario si impegna solo per un’area o per nessuna. |
| `recipient_country_id` | → `res.country` |  | Trattamento dei dati in: Lo Stato in cui il destinatario tratta dati personali; l’informazione alla persona lo indica. |
| `recipient_incomplete` | boolean |  | Stato o garanzia mancante *(calcolato)* |
| `recipient_safeguard` | char |  | Garanzia all’estero: Ciò che protegge i dati fuori dalla Svizzera, ad esempio la protezione adeguata dello Stato (allegato 1 OPDa) o clausole contrattuali tipo. |
| `sequence` | integer |  | Sequenza |
| `speech_model` | char |  | Modello di sintesi vocale: Modello che legge i testi ad alta voce, ad es. tts-1. |
| `speech_model_id` | → `atrion.ai.provider.model` |  | Modello di sintesi vocale dall'elenco *(calcolato)* |
| `status` | selection | sì | Stato |
| `transcription_model` | char |  | Modello di trascrizione: Modello che trasforma il parlato in testo, ad es. whisper-1. |
| `transcription_model_id` | → `atrion.ai.provider.model` |  | Modello di trascrizione dall'elenco *(calcolato)* |
| `url` | char | sì | Indirizzo: Indirizzo dell'API senza / alla fine, ad es. https://api.openai.com/v1. Per Azure Foundry un indirizzo qualsiasi della risorsa, ad es. https://example.services.ai.azure.com. |
| `use_ids` | ⇇ `atrion.ai.use` |  | Utilizzi |


### atrion.oauth.used.token

atrion: token di aggiornamento usato. Modulo `atrion_api`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `grant_id` | → `atrion.oauth.grant` | sì | App collegata |
| `token_hash` | char | sì | Hash |


### res.users.apikeys

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_oauth` | boolean |  | Token OAuth: Emesso dal server OAuth di atrion; solo queste chiavi aprono REST e MCP. |


### atrion.dry.run.session

atrion: esecuzione di prova in più lotti. Modulo `atrion_base`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `key` | char | sì | Chiave: Scelta dal client, una per prova. |
| `memory` | json |  | Memoria: Per tipo, ciò che questo lotto della sessione avrebbe creato. |
| `user_id` | → `res.users` | sì | Utente |


### atrion.import.run

atrion: importazione. Modulo `atrion_base`, eredita `atrion.never.delete.mixin`, `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `counts` | json |  | Record creati: Quanti record di ogni tipo ha creato l'importazione, contati dall'importatore. |
| `counts_text` | text |  | Creati *(calcolato)* |
| `date_end` | datetime |  | Termina |
| `date_start` | datetime |  | Inizio |
| `importer_version` | char |  | Versione dell'importatore |
| `source` | selection | sì | Fonte d'importazione: Sistema precedente da cui provengono i dati. |
| `state` | selection | sì | Stato |
| `user_id` | → `res.users` |  | Avviata da |


### atrion.team.member

atrion: membro di un team. Modulo `atrion_base`, eredita `atrion.archive.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `role_id` | → `atrion.master.team.role` | sì | Ruolo: Che cosa fa la persona in questo team. |
| `team_id` | → `atrion.team` | sì | Team |
| `user_id` | → `res.users` | sì | Persona |


### documents.document

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_date` | date |  | Data del documento |
| `atrion_document_type_id` | → `atrion.document.type` |  | Tipo di documento |
| `atrion_filed_at` | char |  | Archiviato nel record: Un record nella forma «modello,ID»: i suoi documenti e quelli di tutto ciò che ne dipende. *(calcolato)* |
| `atrion_filing` | selection |  | Archiviazione: Di un documento della posta in arrivo. Automatico: atrion lo ha archiviato da solo. Verificato: lo ha archiviato una persona. |
| `atrion_folder` | boolean |  | Cartella di atrion |
| `atrion_language` | selection |  | Lingua: Lingua del testo generato. |
| `atrion_link_ids` | ⇇ `atrion.document.link` |  | Appartiene a |
| `atrion_origin` | selection |  | Origine: Aggiunto: proviene dall’esterno. Generato: atrion lo ha creato da un modello. |
| `atrion_out_of_sight` | boolean |  | Non mostrato in Documenti *(calcolato)* |
| `atrion_reference` | char |  | Riferimento: Numero del documento, p. es. D-2026-1042; uguale per tutte le sue versioni. |
| `atrion_reminded_for` | date |  | Promemoria inviato per: La fine della validità, o il termine di una richiesta, che atrion ha ricordato. |
| `atrion_retain_until` | date |  | Conservato fino al: Ultimo giorno della conservazione; prima il documento può essere archiviato, non eliminato. Vuoto: conservato per sempre. |
| `atrion_sender_id` | → `atrion.party` |  | Mittente |
| `atrion_signed` | boolean |  | Firmato: La versione attuale è la scansione del documento firmato. |
| `atrion_subject` | char |  | Appartiene a: Il record più preciso in cui il documento è archiviato. *(calcolato)* |
| `atrion_template_version_id` | → `atrion.document.template.version` |  | Creato da: La versione rilasciata del modello da cui è stato creato il documento. |
| `atrion_text` | char |  | Nome, testo o riferimento *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `atrion_valid_until` | date |  | Valido fino al |
| `atrion_waiting` | boolean |  | In attesa di archiviazione: È arrivato e non appartiene ancora a nessun record. |
| `audit_history_html` | html |  | Cronologia delle modifiche: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `is_atrion` | boolean |  | Documento di atrion |


### atrion.setting

atrion: impostazione. Modulo `atrion_documents, atrion_settings`, eredita `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `category` | char | sì | Categoria |
| `default` | char |  | Valore predefinito: Vale finché non è impostato alcun valore. |
| `description` | char |  | Descrizione: Che cosa fa l’impostazione. |
| `is_set` | boolean |  | Valore impostato: Se l’istanza ha un valore proprio; altrimenti vale il valore predefinito. *(calcolato)* |
| `key` | char | sì | Chiave: Nome fisso dell’impostazione, <area>.<nome>. |
| `maximum` | char |  | Massimo |
| `minimum` | char |  | Minimo |
| `name` | char | sì | Nome |
| `per_mandate` | boolean |  | Valore proprio per mandato: Se un mandato può avere un valore proprio. |
| `sequence` | integer |  | Sequenza |
| `sequence_id` | → `ir.sequence` |  | Sequenza di numeri |
| `stored_value` | char |  | Valore salvato |
| `type` | selection | sì | Tipo: Il genere di valore che accetta. |
| `value_boolean` | boolean |  | Sì *(calcolato)* |
| `value_display` | char |  | Valore *(calcolato)* |
| `value_ids` | ⇇ `atrion.setting.value` |  | Valori dei mandati |
| `value_text` | char |  | Testo *(calcolato)* |


### atrion.inbox.entry

atrion: documento nella posta in arrivo. Modulo `atrion_inbox`, eredita `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `again_count` | integer |  | Riletture in quel giorno |
| `again_on` | date |  | Riletto il: L'ultimo giorno in cui una persona l'ha chiesto. |
| `ai_model` | char |  | Riconosciuto da: Modello del provider di IA. |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `attempts` | integer |  | Tentativi |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `building_id` | → `atrion.building` |  | Edificio |
| `candidates` | json |  | Possibile: I record possibili per i dati aperti, per campo. |
| `corrected` | boolean |  | Corretto: Una persona ha modificato ciò che atrion aveva trovato. |
| `date` | date |  | Data |
| `document_id` | → `documents.document` | sì | Documento |
| `document_type_id` | → `atrion.document.type` |  | Tipo di documento |
| `duplicate_id` | → `documents.document` |  | Stesso file di |
| `erased` | boolean |  | Dati cancellati: I dati di una persona anonimizzata ne sono stati cancellati: non viene più letto. |
| `error` | char |  | Errore |
| `file_name` | char | sì | File originale: Nome del file al suo arrivo. |
| `filed_at` | datetime |  | Archiviato il |
| `filed_by_id` | → `res.users` |  | Archiviato da |
| `filing` | selection |  | Archiviazione: Automatico: atrion lo ha archiviato da solo. Verificato: lo ha archiviato una persona. |
| `given` | json |  | Inserito a mano: I dati inseriti da una persona; atrion non li tocca. |
| `hint` | selection |  | Avviso |
| `identified` | boolean |  | Comprovato: Più di un nome porta ai record: un indirizzo, un numero o un conto. |
| `identifier_ids` | ⇇ `atrion.inbox.identifier` |  | Conti e numeri |
| `mandate_id` | → `atrion.mandate` |  | Mandato |
| `name` | char |  | Nome: Nome del file del documento, ad es. 2026-12-22 Disdetta Esempio.pdf. |
| `next_try_at` | datetime |  | Prossimo tentativo |
| `own_name` | char |  | Nome inserito a mano |
| `page_count` | integer |  | Numero di pagine |
| `page_ids` | ⇇ `atrion.inbox.page` |  | Pagine |
| `party_id` | → `atrion.party` |  | Parte |
| `property_id` | → `atrion.property` |  | Immobile |
| `proposal` | json |  | Proposta di atrion: I dati che atrion ha trovato da solo. |
| `reading_model` | char |  | Letto da: Modello del provider di IA che ha letto la scansione; vuoto: la ha letta atrion. |
| `recognised` | json |  | Dati riconosciuti: Ciò che l’IA ha letto: per ogni dato il valore, il passaggio e la posizione. |
| `reference` | char |  | Riferimento: Numero del documento, p. es. D-2026-1042; uguale per tutte le sue versioni. *(calcolato)* |
| `replaces_id` | → `documents.document` |  | Nuova versione di: Archiviato come nuova versione di questo documento. |
| `scope` | selection |  | Riguarda: Il documento riguarda l’intero immobile o l’intero mandato, non un singolo oggetto. |
| `sender_email` | char |  | Inviato da |
| `sender_id` | → `atrion.party` |  | Mittente |
| `source` | selection | sì | Arrivato tramite |
| `starts` | integer |  | Avvii del passo: Quante volte il passo è iniziato senza terminare. |
| `state` | selection | sì | Stato dell'elaborazione |
| `status` | selection |  | Stato |
| `step` | selection |  | Passo |
| `subject` | char |  | Oggetto |
| `task_id` | → `mail.activity` |  | Compito |
| `thorough` | boolean |  | Leggi di nuovo: Richiesto da una persona: la prossima lettura confronta più modi di leggere le pagine. |
| `unit_id` | → `atrion.unit` |  | Oggetto |
| `valid_until` | date |  | Valido fino al |


### atrion.inbox.identifier

atrion: numero di conto o di cliente in un documento della posta in arrivo. Modulo `atrion_inbox`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `entry_id` | → `atrion.inbox.entry` | sì | Documento |
| `kind` | selection | sì | Tipo |
| `value` | char | sì | Valore |


### atrion.inbox.page

atrion: pagina di un documento nella posta in arrivo. Modulo `atrion_inbox`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `entry_id` | → `atrion.inbox.entry` | sì | Voce |
| `image` | binary |  | Immagine |
| `number` | integer | sì | Pagina |
| `ratio` | float |  | Altezza per larghezza |
| `words` | json |  | Parole: [testo, sinistra, alto, larghezza, altezza] di ogni parola, come parti della larghezza e dell’altezza. |


### atrion.inbox.rule

atrion: regola della posta in arrivo. Modulo `atrion_inbox`, eredita `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `checked_count` | integer |  | Verificato: Documenti riconosciuti da atrion e archiviati da una persona. *(calcolato)* |
| `document_type_id` | → `atrion.document.type` | sì | Tipo di documento |
| `filing` | selection | sì | Archiviazione: Archivia automaticamente: senza una persona, se tipo, record e date sono chiari. Un documento che richiede una parte è sempre verificato. |
| `needs_party` | boolean |  | Richiede una parte: Ad es. una disdetta, ma non una polizza assicurativa. *(calcolato)* |
| `right_share` | float |  | Riconosciuti correttamente (%): Documenti verificati di cui nessuno ha modificato ciò che atrion aveva trovato. *(calcolato)* |
| `sequence` | integer |  | Sequenza |
| `task` | char |  | Compito: Cosa c’è da fare, ad es. confermare la disdetta. |
| `task_user_id` | → `res.users` |  | Compito per: Riceve un compito per ogni documento archiviato. |


### atrion.kai

atrion: Kai. Modulo `atrion_kai`, eredita `atrion.history.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `access` | selection |  | Fare domande *(calcolato)* |
| `accounting` | boolean |  | Contabilità: Kai legge fatture, pagamenti, partite aperte e saldi per le persone con diritti nella contabilità. Quello che trova va al provider di IA. |
| `areas` | char |  | Ambiti *(calcolato)* |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `canton` | selection |  | Cantone: Il cantone le cui regole contano quando la domanda non riguarda alcun immobile. All'inizio è quello dell'indirizzo della ditta. Nessuno: Kai risponde secondo il diritto federale e segnala ciò che dipende dal cantone. *(calcolato)* |
| `country` | selection | sì | Paese: Il paese il cui diritto conta quando la domanda non riguarda alcun immobile. |
| `country_cantons` | json |  | Cantoni del paese *(calcolato)* |
| `created` | datetime |  | Preparato |
| `documents` | boolean |  | Documenti: Kai trova documenti e ne legge il testo, con i diritti della persona che chiede. Il testo va al provider di IA. |
| `embedding_model` | char |  | Modello di embedding: Il modello nel file che trasforma una domanda in numeri, con l'inizio della sua revisione. *(calcolato)* |
| `file_format` | char |  | Formato *(calcolato)* |
| `file_id` | integer |  | File *(calcolato)* |
| `has_previous` | boolean |  | File precedente conservato *(calcolato)* |
| `inbox` | boolean |  | Posta in arrivo ed e-mail: Kai legge i documenti e le e-mail della posta in arrivo per le persone con il ruolo atrion Posta in arrivo e i messaggi sui record che una persona vede. Il testo va al provider di IA. |
| `mcp` | boolean |  | Kai tramite MCP |
| `model` | selection |  | Modello *(calcolato)* |
| `own_canton` | char |  | Cantone scelto |
| `passage_count` | integer |  | Passaggi |
| `problem` | char |  | Perché Kai non può rispondere *(calcolato)* |
| `records` | boolean |  | Dati di atrion: Kai consulta tutto ciò che atrion offre tramite MCP, per esempio mandati, immobili, oggetti, contratti di locazione e conduttori, con i diritti della persona che chiede. Quello che trova va al provider di IA con la domanda. |
| `sorting` | boolean |  | Ordina i passaggi con il modello: Il modello ordina i 30 passaggi migliori della prima ricerca prima che Kai legga i 10 migliori. È una chiamata in più al fornitore di IA per ogni domanda, con i relativi costi, e richiede fino a 8 secondi. Senza risposta in tempo, l'ordine resta. |
| `source_count` | integer |  | Fonti |
| `state` | selection |  | File delle conoscenze *(calcolato)* |
| `web` | boolean |  | Internet: Kai cerca in internet quando le sue conoscenze non bastano, tramite OpenAI o Azure Foundry. Il fornitore addebita ogni ricerca e la trasmette al suo motore di ricerca; Kai omette persone e indirizzi. Dopo che Kai ha letto documenti, e-mail, la contabilità o una pagina di internet, solo le domande digitate dalla persona determinano che cosa si cerca. |


### atrion.kai.house

atrion: regole interne. Modulo `atrion_kai`, eredita `atrion.archive.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `date` | date | sì | Stato al |
| `management_unit_id` | → `atrion.management.unit` | sì | Amministrazione: Solo le persone i cui team lavorano per questa amministrazione ne ricevono risposte. |
| `name` | char | sì | Titolo |
| `text` | text | sì | Testo |
| `vectors` | json |  | Vettori |


### atrion.kai.message

atrion: risposta di Kai. Modulo `atrion_kai`, eredita `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `answer` | json |  | Risposta: Blocchi di testo, ciascuno con i numeri delle sue fonti. |
| `answer_text` | text |  | Risposta come testo *(calcolato)* |
| `asked_in` | json |  | Chiesto in: Lingua, fuso orario e società della pagina. |
| `asked_on` | datetime | sì | Chiesto il |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `delivered` | json |  | Come mostrato: La risposta e le sue fonti come le mostra ogni canale: senza le fonti di cui è stato salvato solo il titolo. *(calcolato)* |
| `error` | char |  | Problema: Perché Kai non ha risposto. |
| `interrupted` | boolean |  | Interrotto *(calcolato)* |
| `lists` | json |  | Elenchi: Da quali record proviene un numero della risposta, secondo il numero della fonte: solo i loro ID, ciò che è stato chiesto e i totali. Vengono riletti quando qualcuno apre l'elenco. |
| `model` | char |  | Modello |
| `outside` | boolean |  | Ha letto testi di altri: Sono stati letti documenti, e-mail, la contabilità o pagine di internet: da quel momento solo le domande digitate dalla persona determinano che cosa si cerca in internet. |
| `question_id` | → `atrion.kai.question` | sì | Domanda |
| `sources` | json |  | Fonti: I passaggi su cui si basa la risposta, come erano allora. |
| `started_on` | datetime |  | Risposta iniziata il |
| `state` | selection | sì | Stato |
| `text` | text | sì | Chiesto il |


### atrion.kai.question

atrion: domanda a Kai. Modulo `atrion_kai`, eredita `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `about_id` | many2one_reference |  | Sul record: Il record da cui la persona ha aperto Kai. Solo quale è: Kai lo rilegge per ogni domanda. |
| `about_model` | char |  | Sul modello |
| `about_name` | char |  | Riferimento *(calcolato)* |
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `canton` | selection |  | Cantone: Il cantone le cui regole contano quando nessun immobile lo indica. Nessuno: tutto il paese, secondo il diritto federale. |
| `country` | selection | sì | Paese: Il paese il cui diritto conta. |
| `feedback` | selection |  | Feedback: La pagina lo chiede quando la persona archivia la conversazione. |
| `feedback_text` | text |  | Osservazione sulla conversazione: Che cosa andava bene o era sbagliato, con le parole della persona. |
| `message_ids` | ⇇ `atrion.kai.message` |  | Messaggi |
| `municipality` | selection |  | Comune: Quali regole comunali valgono quando nessun immobile lo dice. Nessuna: Kai chiede di quale comune si tratta dove decide il comune. |
| `name` | char | sì | Titolo |
| `number` | integer | sì | Numero |


### atrion.kai.source

atrion: fonte di Kai. Modulo `atrion_kai`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `art` | char |  | Tipo |
| `date` | char |  | Data |
| `date_end` | char |  | Vale fino al |
| `date_start` | char |  | Vale dal |
| `day` | date |  | Primo giorno della data |
| `municipality` | char |  | Comune |
| `name` | char |  | Titolo |
| `number` | char |  | Numero |
| `origin` | selection |  | Origine |
| `standing` | selection |  | Stato annotato |
| `status` | selection |  | Stato *(calcolato)* |
| `text` | char |  | Cerca *(calcolato)* |
| `words` | text |  | Parole |
| `year` | integer |  | Anno |


### res.partner.industry

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `code` | char |  | Codice: Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. |
| `locked` | boolean |  | Bloccato: Fornito con atrion e di sola lettura: atrion si basa sui suoi codici. *(calcolato)* |
| `name_translations` | html |  | Traduzioni: Il nome in ogni lingua attiva. *(calcolato)* |
| `sequence` | integer |  | Sequenza |


### l10n_ch.address.type

Tipo di indirizzo. Modulo `atrion_master_data, l10n_ch_address`, eredita `atrion.master.locked.mixin`, `l10n_ch.address.code.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `code` | char | sì | Codice: Chiave tecnica; le interfacce vi fanno riferimento per indicare il valore. |
| `locked` | boolean |  | Bloccato: Fornito con atrion e di sola lettura: atrion si basa sui suoi codici. *(calcolato)* |
| `name` | char | sì | Nome |
| `name_translations` | html |  | Traduzioni: Il nome in ogni lingua attiva. *(calcolato)* |
| `official_code` | char |  | Codice ufficiale: Codice dello standard svizzero (eCH). |
| `partner_type` | char | sì | Tipo di indirizzo Odoo: Valore del campo tipo di un indirizzo di questo tipo. |
| `sequence` | integer |  | Sequenza |


### l10n_ch.legal.form

Forma giuridica. Modulo `atrion_master_data, l10n_ch_company`, eredita `atrion.master.locked.mixin`, `l10n_ch.company.code.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `code` | char | sì | Codice: Chiave tecnica; le interfacce vi fanno riferimento per indicare il valore. |
| `commercial_register` | boolean |  | Nel registro di commercio: Forme giuridiche del gruppo 01, iscritte nel registro di commercio. |
| `locked` | boolean |  | Bloccato: Fornito con atrion e di sola lettura: atrion si basa sui suoi codici. *(calcolato)* |
| `name` | char | sì | Nome |
| `name_translations` | html |  | Traduzioni: Il nome in ogni lingua attiva. *(calcolato)* |
| `official_code` | char |  | Codice ufficiale: Codice dello standard svizzero (eCH). |
| `sequence` | integer |  | Sequenza |


### l10n_ch.gender

Sesso. Modulo `atrion_master_data, l10n_ch_person`, eredita `atrion.master.locked.mixin`, `l10n_ch.person.code.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `code` | char | sì | Codice: Chiave tecnica; le interfacce vi fanno riferimento per indicare il valore. |
| `locked` | boolean |  | Bloccato: Fornito con atrion e di sola lettura: atrion si basa sui suoi codici. *(calcolato)* |
| `name` | char | sì | Nome |
| `name_translations` | html |  | Traduzioni: Il nome in ogni lingua attiva. *(calcolato)* |
| `official_code` | char |  | Codice ufficiale: Codice dello standard svizzero (eCH). |
| `sequence` | integer |  | Sequenza |


### l10n_ch.marital.status

Stato civile. Modulo `atrion_master_data, l10n_ch_person`, eredita `atrion.master.locked.mixin`, `l10n_ch.person.code.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `code` | char | sì | Codice: Chiave tecnica; le interfacce vi fanno riferimento per indicare il valore. |
| `locked` | boolean |  | Bloccato: Fornito con atrion e di sola lettura: atrion si basa sui suoi codici. *(calcolato)* |
| `name` | char | sì | Nome |
| `name_translations` | html |  | Traduzioni: Il nome in ogni lingua attiva. *(calcolato)* |
| `official_code` | char |  | Codice ufficiale: Codice dello standard svizzero (eCH). |
| `sequence` | integer |  | Sequenza |


### l10n_ch.residence.permit

Permesso per stranieri. Modulo `atrion_master_data, l10n_ch_person`, eredita `atrion.master.locked.mixin`, `l10n_ch.person.code.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `card_letter` | char |  | Lettera del permesso: Lettera del permesso, ad esempio B. |
| `code` | char | sì | Codice: Chiave tecnica; le interfacce vi fanno riferimento per indicare il valore. |
| `locked` | boolean |  | Bloccato: Fornito con atrion e di sola lettura: atrion si basa sui suoi codici. *(calcolato)* |
| `name` | char | sì | Nome |
| `name_translations` | html |  | Traduzioni: Il nome in ogni lingua attiva. *(calcolato)* |
| `official_code` | char |  | Codice ufficiale: Codice dello standard svizzero (eCH). |
| `sequence` | integer |  | Sequenza |


### atrion.contact.relation

atrion: relazione tra due contatti. Modulo `atrion_parties`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `category` | selection |  | Categoria |
| `contact_id` | → `res.partner` | sì | Contatto: Il contatto rappresentato, ad es. la persona sotto curatela. |
| `correction_note` | text |  | Nota di correzione |
| `correspondence_to` | selection | sì | Posta a: Predefinito dal tipo; modificabile per relazione. |
| `date_end` | date |  | Fino al: Ultimo giorno di validità; vuoto finché il periodo è aperto. |
| `date_start` | date | sì | Dal |
| `end_reason_id` | → `atrion.master.relation.end.reason` |  | Motivo della fine |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `note` | text |  | Osservazione |
| `other_contact_id` | → `res.partner` |  | Persona *(calcolato)* |
| `reference` | char |  | Base: Ad es. decisione ARP del 12.02.2027, procura del … |
| `related_contact_id` | → `res.partner` | sì | Rappresentanza: La rappresentanza, ad es. la curatela. |
| `relation_type_id` | → `atrion.master.relation.type` | sì | Tipo |
| `scope` | selection | sì | Portata: Solo informazione: atrion la mostra con il contratto e non verifica firme. |
| `side_label` | char |  | Relazione *(calcolato)* |


### atrion.merged.contact

atrion: contatto unito. Modulo `atrion_parties`, eredita `atrion.history.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `former_id` | integer |  | ID precedente del database: Con esso il registro di audit e le chiamate di un provider di IA indicano ancora il contatto unito. |
| `merged_contact_uuid` | char |  | ID precedente |
| `merged_on` | datetime |  | Unito il |
| `name` | char |  | Nome precedente |
| `number` | char |  | Numero precedente |
| `partner_id` | → `res.partner` | sì | Unito in |


### atrion.quality.check

atrion: controllo dei dati. Modulo `atrion_quality`, eredita `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `batch_size` | integer |  | Record per esecuzione: Per i controlli che interrogano un registro online: dopo questo numero di record i risultati vengono salvati. L'esecuzione prosegue finché ha tempo, la successiva riprende da lì. |
| `category` | selection |  | Categoria |
| `code` | char | sì | Codice |
| `cursor` | integer |  | Ultimo record controllato: Dove riprende l'esecuzione successiva, per i controlli eseguiti a parti. |
| `description` | text |  | Descrizione |
| `enabled` | boolean |  | Attivo: Il controllo viene eseguito in background al suo intervallo. |
| `interval` | selection | sì | Intervallo |
| `last_checked` | integer |  | Controllati nell'ultima esecuzione |
| `last_error` | char |  | Errore dell'ultima esecuzione |
| `last_run_at` | datetime |  | Ultima esecuzione |
| `name` | char | sì | Nome |
| `next_run_at` | datetime |  | Prossima esecuzione |
| `open_count` | integer |  | Risultati attivi *(calcolato)* |
| `run_requested` | boolean |  | In attesa di esecuzione: Avviato a mano dall'elenco: viene eseguito in background nei prossimi minuti. |
| `sequence` | integer |  | Sequenza |
| `source` | selection |  | Fonte: Il registro con cui il controllo confronta. |


### atrion.quality.finding

atrion: risultato di un controllo dei dati. Modulo `atrion_quality`, eredita `atrion.chosen.mandates.mixin`, `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `category` | selection |  | Categoria |
| `check_id` | → `atrion.quality.check` | sì | Controllo |
| `company_id` | → `res.company` |  | Ditta |
| `details` | char |  | Valore attuale salvato |
| `details_shown` | char |  | Valore attuale *(calcolato)* |
| `done_at` | datetime |  | Risolto |
| `first_found_at` | datetime |  | Trovato |
| `last_found_at` | datetime |  | Ultimo rilevamento |
| `mandate_id` | → `atrion.mandate` |  | Mandato |
| `next_step` | selection |  | Prossimo passo |
| `personal` | boolean |  | Dati personali protetti |
| `problem` | selection | sì | Problema |
| `record_name` | char |  | Record |
| `res_id` | many2one_reference | sì | ID del record |
| `res_model` | char | sì | Modello |
| `state` | selection | sì | Stato |
| `suggestion` | char |  | Proposta salvata |
| `suggestion_data` | json |  | Dati della proposta |
| `suggestion_shown` | char |  | Proposta *(calcolato)* |
| `translations` | json |  | Testi in ogni lingua |
| `without_egid` | boolean |  | Edificio senza EGID *(calcolato)* |


### atrion.setting.value

atrion: valore di un’impostazione per un mandato. Modulo `atrion_settings`, eredita `atrion.history.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `audit_history_html` | html |  | Cronologia: Le modifiche e gli eventi di questo record come li ha registrati l'audit; compaiono circa un minuto dopo. *(calcolato)* |
| `mandate_id` | → `atrion.mandate` | sì | Mandato |
| `setting_id` | → `atrion.setting` | sì | Impostazione |
| `stored_value` | char | sì | Valore salvato |
| `value_display` | char |  | Valore *(calcolato)* |


### l10n_ch.gwr.cache

Svizzera: risposta del REA conservata per un giorno. Modulo `l10n_ch_gwr`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `fetched_at` | datetime | sì | Recuperato il |
| `key` | char | sì | Chiave |
| `payload` | text | sì | Contenuto |


### l10n_ch.post.house

Numero civico della Posta. Modulo `l10n_ch_locality`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `building_names` | text |  | Nomi degli edifici: Uno per riga. |
| `hauskey` | integer | sì | Chiave della casa |
| `missing_since` | date |  | Manca dal: Se la voce manca anche nel file successivo, viene eliminata. |
| `number` | char |  | Numero: Con il suffisso, ad es. 12a; vuoto se la via non ne ha. |
| `official` | boolean |  | Ufficiale: Numero della misurazione ufficiale. |
| `street_id` | → `l10n_ch.post.street` | sì | Via |


### l10n_ch.post.postcode

NPA della Posta. Modulo `l10n_ch_locality`, eredita `l10n_ch.label.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `additional_number` | char |  | Cifra supplementare |
| `bfs_number` | integer |  | Numero UST |
| `canton` | char |  | Cantone |
| `language` | selection |  | Lingua |
| `name` | char | sì | Nome |
| `onrp` | integer | sì | ONRP: Chiave del NPA presso la Posta. |
| `other_names` | text |  | Altri nomi: Uno per riga. |
| `run_id` | → `l10n_ch.locality.run` |  | Ultimo aggiornamento |
| `short_name` | char |  | Nome breve: 18 caratteri. |
| `valid_from` | date |  | Valido dal |
| `valid_to` | date |  | Valido fino al |
| `zip` | char | sì | NPA |
| `zip_type` | selection | sì | Tipo di NPA |


### l10n_ch.post.street

Via o nome di edificio della Posta. Modulo `l10n_ch_locality`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `canton` | char |  | Cantone *(calcolato)* |
| `house_count` | integer |  | Numero di numeri civici *(calcolato)* |
| `house_ids` | ⇇ `l10n_ch.post.house` |  | Numeri civici |
| `kind` | selection | sì | Tipo |
| `locality` | char |  | Località *(calcolato)* |
| `missing_since` | date |  | Manca dal: Se la voce manca anche nel file successivo, viene eliminata. |
| `name` | char | sì | Nome |
| `official` | boolean |  | Ufficiale: Nome della misurazione ufficiale. |
| `other_names` | text |  | Altri nomi: Uno per riga. |
| `postcode_id` | → `l10n_ch.post.postcode` | sì | NPA della Posta |
| `short_name` | char |  | Nome breve |
| `strid` | integer | sì | STRID: Chiave della via presso la Posta. |
| `zip` | char | sì | NPA |


### l10n_ch.postcode

NPA svizzero. Modulo `l10n_ch_locality`, eredita `l10n_ch.label.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `additional_number` | char |  | Cifra supplementare |
| `canton` | char |  | Sigla del cantone |
| `city_id` | → `res.city` |  | Località |
| `coord_e` | float |  | Est (MN95) *(calcolato)* |
| `coord_n` | float |  | Nord (MN95) *(calcolato)* |
| `country_id` | → `res.country` |  | Paese |
| `language` | selection |  | Lingua |
| `municipality_id` | → `l10n_ch.municipality` |  | Comune *(calcolato)* |
| `municipality_ids` | ⇄ `l10n_ch.municipality` |  | Tutti i comuni: Tutti i comuni in cui si estende la località. *(calcolato)* |
| `name` | char |  | Nome |
| `post_postcode_id` | → `l10n_ch.post.postcode` |  | NPA della Posta |
| `source` | selection |  | Fonte |
| `state_id` | → `res.country.state` |  | Cantone |
| `valid_from` | date |  | Valido dal |
| `valid_to` | date |  | Valido fino al |
| `zip` | char |  | NPA |
| `zip_type` | selection |  | Tipo di NPA |


### l10n_ch.price.index

Indice nazionale dei prezzi al consumo. Modulo `l10n_ch_rent_index`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `base_month` | date | sì | Base dell'indice: Il mese il cui indice è di 100 punti. |
| `manual` | boolean |  | Inserito a mano |
| `month` | date | sì | Mese |
| `published_on` | date |  | Pubblicato il: Senza giorno, il valore è considerato pubblicato dal secondo mese dopo il proprio. |
| `run_id` | → `l10n_ch.price.index.run` |  | Ultimo aggiornamento |
| `value` | float | sì | Indice |


### l10n_ch.price.index.run

Aggiornamento dell'indice nazionale dei prezzi al consumo. Modulo `l10n_ch_rent_index`, eredita `l10n_ch.register.run`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `count_archived` | integer |  | Non più valido |
| `count_created` | integer |  | Nuovi |
| `count_kept` | integer |  | Inserimenti manuali mantenuti |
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
| `source_url` | char |  | Fonte |
| `started_at` | datetime | sì | Avviato |
| `state` | selection | sì | Stato |
| `trigger` | selection | sì | Attivazione |
| `unchanged_file` | boolean |  | Stesso file dell'ultima volta |
| `user_id` | → `res.users` |  | Avviato da |


### l10n_ch.reference.rate

Tasso ipotecario di riferimento svizzero. Modulo `l10n_ch_rent_index`, eredita `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `checked_on` | date | sì | Ultima conferma il: Il giorno in cui questo tasso è stato confrontato l'ultima volta con la pubblicazione dell'Ufficio federale delle abitazioni. |
| `rate` | float | sì | Tasso (%) |
| `source_url` | char |  | Fonte |
| `valid_from` | date | sì | Valido dal |
