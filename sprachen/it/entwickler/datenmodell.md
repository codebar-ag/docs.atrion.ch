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
    Mandato }o--o| Team : "team"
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

atrion: mandato. Modulo `atrion_api, atrion_base, atrion_contracts, atrion_documents, atrion_mandates, atrion_properties`, eredita `atrion.chosen.mandates.mixin`, `atrion.contract.rent.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_document_count` | integer |  | Numero di documenti *(calcolato)* |
| `atrion_documents_folder_id` | → `documents.document` |  | Cartella dei documenti |
| `atrion_map_sight` | selection |  | Diritto *(calcolato)* |
| `atrion_map_user_id` | → `res.users` |  | Utente *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `building_count` | integer |  | Numero di edifici *(calcolato)* |
| `company_id` | → `res.company` | sì | Ditta |
| `contract_rent` | monetary |  | Pigione contrattuale al mese: Pigione lorda al mese dei contratti in corso oggi. *(calcolato)* |
| `contract_rent_currency_id` | → `res.currency` |  | Valuta della pigione contrattuale *(calcolato)* |
| `date_end` | date |  | Fine dell'amministrazione |
| `date_start` | date | sì | Inizio dell'amministrazione |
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
| `property_ids` | ⇇ `atrion.property` |  | Proprietà |
| `retention_years` | integer | sì | Conservazione (anni): Almeno 10 anni (CO art. 958f). |
| `state` | selection | sì | Stato |
| `team_id` | → `atrion.team` |  | Team: Il team che segue questo mandato. |
| `termination_date` | date |  | Disdetto il |
| `termination_reason_id` | → `atrion.master.termination.reason` |  | Motivo della disdetta |
| `unit_count` | integer |  | Numero di oggetti *(calcolato)* |
| `vacancy_count` | integer |  | Oggetti sfitti: Oggetti sfitti oggi per un motivo che conta nel tasso di sfitto. *(calcolato)* |
| `vat_liable` | boolean |  | Assoggettato all'IVA: La contabilità del mandato è iscritta nel registro IVA, con il numero IVA della società del mandato. |
| `vat_liable_start` | date |  | Assoggettato all'IVA dal |
| `vat_option` | boolean |  | Opzione IVA: Valore predefinito per i nuovi immobili del mandato: opzione IVA dall'inizio della loro amministrazione. L'opzione stessa è gestita per immobile (#129). |


## Parti e appartenenze

Una parte è una persona, un'azienda o una comunione (ad esempio una comunione ereditaria). I suoi membri sono contatti con ruolo, quota e periodo.

### atrion.party

atrion: parte. Modulo `atrion_contracts, atrion_documents, atrion_mandates, atrion_parties, atrion_properties`, eredita `atrion.archive.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_document_count` | integer |  | Numero di documenti *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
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

atrion: appartenenza a una parte. Modulo `atrion_parties`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `contact_id` | → `res.partner` | sì | Membro |
| `correction_note` | text |  | Nota di correzione |
| `date_end` | date |  | Membro fino al: Ultimo giorno di validità; vuoto finché il periodo è aperto. |
| `date_start` | date | sì | Membro dal |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | Motivo della fine |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `party_has_shares` | boolean |  | La parte ha quote: Solo una comunione il cui tipo prevede quote ne ha; persona, ditta e tipi senza quote non mostrano la colonna Quota. *(calcolato)* |
| `party_id` | → `atrion.party` | sì | Parte |
| `role_id` | → `atrion.master.membership.role` | sì | Ruolo |
| `role_label` | char |  | Ruolo del membro: Il ruolo secondo il genere del membro: proprietaria, proprietario, altrimenti neutro. *(calcolato)* |
| `share` | float |  | Quota: Frazione tra 0 e 1, per esempio una quota di comproprietà. |


## Contatti

I contatti sono i `res.partner` di Odoo. atrion aggiunge campi con il prefisso `atrion_` e gestisce i canali di comunicazione in un modello proprio.

### res.partner

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_anonymised_on` | datetime |  | Anonimizzato il: I dati personali di questo contatto sono stati cancellati definitivamente. |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_communication_ids` | ⇇ `atrion.communication` |  | Altri recapiti: Numeri di telefono, indirizzi e-mail e siti web oltre ai valori principali del contatto. |
| `atrion_contact_person_ids` | ⇇ `res.partner` |  | Persone di contatto: Persone che lavorano per questa azienda (#248). |
| `atrion_dispute_note` | text |  | Menzione di contestazione: La persona contesta dati che non possono essere verificati o che devono essere conservati; la menzione accompagna i dati ovunque siano mostrati (art. 32 cpv. 3 LPD). |
| `atrion_has_mandate` | boolean |  | Appartiene a un mandato: Titolare di un mandato, proprietario di uno dei suoi immobili o oggetti, o membro di una tale parte. *(calcolato)* |
| `atrion_is_party_address` | boolean |  | Indirizzo di una comunione: Il contatto indirizzo di una parte comunione; non è mai esso stesso membro. |
| `atrion_lease_count` | integer |  | Contratti del contatto: Contratti di locazione delle parti di cui il contatto è o era membro. *(calcolato)* |
| `atrion_managed` | boolean |  | Contatto atrion: Impostato da atrion quando utilizza questo contatto. Le viste di atrion, REST e MCP mostrano solo questi. |
| `atrion_membership_ids` | ⇇ `atrion.party.membership` |  | Appartenenze a parti |
| `atrion_merged_ids` | ⇇ `atrion.merged.contact` |  | Contatti uniti: Duplicati uniti in questo contatto, con le loro chiavi d'importazione. |
| `atrion_name_key` | char |  | Nome per la ricerca di duplicati |
| `atrion_notification_channel_id` | → `atrion.master.notification.channel` |  | Canale di notifica: Come lettere e comunicazioni raggiungono il contatto. |
| `atrion_party_count` | integer |  | Numero di parti: Parti di cui il contatto è oggi membro o di cui è l'indirizzo. *(calcolato)* |
| `atrion_party_id` | → `atrion.party` |  | Parte di questo indirizzo *(calcolato)* |
| `atrion_property_count` | integer |  | Numero di immobili delle sue parti: Immobili che le sue parti possiedono oggi. *(calcolato)* |
| `atrion_relation_badge` | char |  | Badge della relazione: Ad es. «sotto curatela» finché una curatela è in corso. *(calcolato)* |
| `atrion_relation_ids` | ⇄ `atrion.contact.relation` |  | Relazioni: Relazioni del contatto in entrambe le direzioni, in corso e terminate. *(calcolato)* |
| `atrion_search_key` | char |  | Chiave di ricerca: Nome breve per trovare rapidamente il contatto. |
| `atrion_self_id` | → `res.partner` |  | Nome: Il contatto stesso, affinché un elenco mostri il suo nome come link. *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `company_type` | selection |  | Tipo di contatto: Passa da persona a ditta e viceversa; equivale a «È un'azienda». *(calcolato)* |
| `industry_id` | → `res.partner.industry` |  | Settore/professione: Settore di un'azienda o professione di una persona; gestito nei dati di base. |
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
| `atrion_usage_id` | → `atrion.master.bank.usage` |  | Utilizzo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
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
| `atrion_is_management_company` | boolean |  | Società di amministrazione: L'amministrazione immobiliare stessa, a differenza delle società dei suoi mandati. |
| `atrion_mandate_id` | → `atrion.mandate` |  | Mandato: Impostato per la società di un mandato. |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |


### atrion.management.unit

atrion: amministrazione. Modulo `atrion_base, atrion_documents, atrion_properties`, eredita `atrion.master.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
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
| `team_ids` | ⇄ `atrion.team` |  | Team: I team che lavorano per questa amministrazione. |
| `unit_count` | integer |  | Numero di oggetti *(calcolato)* |
| `user_ids` | ⇄ `res.users` |  | Utenti: Gli atrion User che vedono i mandati di questa amministrazione. |


### atrion.team

atrion: team. Modulo `atrion_base`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `clerk_user_id` | → `res.users` |  | Addetto |
| `code` | char |  | Codice: Chiave breve fissa del team, ad es. il suo numero in Rimo (``verwgebiet``). |
| `email` | char |  | E-mail |
| `management_unit_ids` | ⇄ `atrion.management.unit` |  | Amministrazioni: Le amministrazioni per cui lavora il team. |
| `mandate_count` | integer |  | Numero di mandati *(calcolato)* |
| `mandate_ids` | ⇇ `atrion.mandate` |  | Mandati |
| `member_ids` | ⇄ `res.users` |  | Membri |
| `name` | char | sì | Nome |
| `phone` | char |  | Telefono |
| `responsible_user_id` | → `res.users` |  | Responsabile |
| `sequence` | integer |  | Sequenza |


### res.users

Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `atrion_management_unit_ids` | ⇄ `atrion.management.unit` |  | Amministrazioni: Un atrion User vede solo i mandati di queste amministrazioni. |
| `atrion_team_ids` | ⇄ `atrion.team` |  | Team: I team di cui l'utente è membro. |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |


## Patrimonio immobiliare

Un immobile appartiene a un mandato, ha edifici e si compone di oggetti. Proprietà, pigione teorica e chiavi di ripartizione sono intervalli di tempo con un inizio e una fine.

### atrion.property

atrion: immobile. Modulo `atrion_contracts, atrion_documents, atrion_properties, atrion_quality`, eredita `atrion.chosen.mandates.mixin`, `atrion.contract.rent.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `atrion.vat.option.mixin`, `l10n_ch.address.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `allocation_keys_html` | html |  | Chiavi di ripartizione *(calcolato)* |
| `analytic_account_id` | → `account.analytic.account` |  | Conto analitico: Creato con l'immobile nel piano «Immobili» della società del mandato; codice e nome seguono l'immobile. |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_document_count` | integer |  | Numero di documenti *(calcolato)* |
| `atrion_documents_folder_id` | → `documents.document` |  | Cartella dei documenti |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `building_count` | integer |  | Numero di edifici *(calcolato)* |
| `building_ids` | ⇇ `atrion.building` |  | Edifici |
| `canton_id` | → `res.country.state` |  | Cantone |
| `city` | char | sì | Luogo |
| `city_id` | → `res.city` |  | Località: La località ufficiale del numero postale. |
| `company_id` | → `res.company` |  | Ditta |
| `condominium_house_html` | html |  | Vista dell'immobile *(calcolato)* |
| `condominium_html` | html |  | Unità PPP *(calcolato)* |
| `contract_rent` | monetary |  | Pigione contrattuale al mese: Pigione lorda al mese dei contratti in corso oggi. *(calcolato)* |
| `contract_rent_currency_id` | → `res.currency` |  | Valuta della pigione contrattuale *(calcolato)* |
| `country_id` | → `res.country` | sì | Paese |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `date_end` | date |  | Fine dell'amministrazione |
| `date_start` | date | sì | Inizio dell'amministrazione |
| `egrid` | char |  | EGRID: Identificatore federale del fondo: CH e 12 cifre. |
| `end_reason` | text |  | Motivo della fine: Perché l'amministrazione dell'immobile termina. |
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
| `city` | char | sì | Luogo |
| `city_id` | → `res.city` |  | Località: La località ufficiale del numero postale. |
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
| `ancillary_room_ids` | ⇇ `atrion.unit.ancillary.room` |  | Locali accessori: Locali che gli inquilini usano da soli, ad es. la cantina K 05. |
| `area_m2` | float |  | Superficie (m²): Superficie locabile. |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_document_count` | integer |  | Numero di documenti *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `building_id` | → `atrion.building` |  | Edificio: Obbligatorio tranne per oggetti esterni, p. es. un posteggio esterno. |
| `building_name` | char |  | Nome dell'edificio: Proposto da via e numero se vuoto. *(calcolato)* |
| `company_id` | → `res.company` |  | Ditta |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `end_reason` | char |  | Motivo della fine: Perché l'oggetto è terminato, indicato all'archiviazione. |
| `equipment_ids` | ⇄ `atrion.master.equipment` |  | Dotazione: Che cosa ha l'oggetto, ad es. lavastoviglie, balcone, parquet. |
| `ewid` | integer |  | EWID: Identificatore federale dell'abitazione (REA) nell'EGID dell'edificio: da 1 a 999. |
| `external_number_ids` | ⇇ `atrion.unit.external.number` |  | Numeri esterni |
| `first_vacancy_start` | date |  | Inizio del primo sfitto: Conservato quando un'altra occupazione sostituisce il primo sfitto, per ripristinarlo se questa si sposta. |
| `fit_out_standard_id` | → `atrion.master.fit.out.standard` |  | Standard di finitura: Come è rifinito l'oggetto, ad es. superiore. |
| `floor_id` | → `atrion.master.floor` |  | Piano |
| `full_number` | char |  | Numero completo: Numero d'immobile e d'oggetto, p. es. 12/101. |
| `is_condominium` | boolean |  | Proprietà per piani (PPP): Il mandato è di tipo PPP: gli oggetti hanno propri proprietari. *(calcolato)* |
| `key_override_ids` | ⇇ `atrion.unit.key.override` |  | Chiavi sovrascritte |
| `lease_count` | integer |  | Numero di contratti di locazione *(calcolato)* |
| `lease_date_end` | date |  | Affittato fino al *(calcolato)* |
| `lease_date_start` | date |  | Affittato dal *(calcolato)* |
| `lease_gross` | monetary |  | Pigione lorda del contratto *(calcolato)* |
| `lease_id` | → `atrion.lease` |  | Contratto di locazione oggi *(calcolato)* |
| `lease_ids` | ⇇ `atrion.lease` |  | Contratti di locazione |
| `lease_name` | char |  | Designazione nel contratto: Predefinito: il nome. |
| `lease_note` | text |  | Nota per il contratto |
| `lease_sequence` | integer |  | Ultimo numero di contratto: Numero progressivo dell’ultimo contratto dell’oggetto; un numero non è mai assegnato due volte. |
| `lease_tenant_id` | → `atrion.party` |  | Conduttore attuale *(calcolato)* |
| `mandate_id` | → `atrion.mandate` |  | Mandato *(calcolato)* |
| `name` | char | sì | Nome: Proposto da tipo, locali, piano e posizione, p. es. «Appartamento di 3.5 locali, 2° piano sinistra». |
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
| `shared_facility_ids` | ⇄ `atrion.master.shared.facility` |  | Uso comune: Locali e superfici che gli inquilini condividono con altri, ad es. la lavanderia. |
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

atrion: proprietà di un immobile. Modulo `atrion_properties`, eredita `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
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
| `share` | float | sì | Quota: Frazione tra 0 e 1, mostrata in %; p. es. 0.5 per la metà. |


### atrion.unit.ownership

atrion: proprietario di un oggetto PPP. Modulo `atrion_properties`, eredita `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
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
| `share` | float | sì | Quota: Frazione tra 0 e 1, mostrata in %; 1 quando la parte possiede l'oggetto da sola. |
| `unit_id` | → `atrion.unit` | sì | Oggetto |


### atrion.unit.target.rent

atrion: pigione teorica di un oggetto. Modulo `atrion_properties`, eredita `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.rent.mixin`, `atrion.time.slice.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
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
| `company_id` | → `res.company` |  | Ditta |
| `number` | char |  | Numero: Numero del locale, ad es. K 05. |
| `property_id` | → `atrion.property` |  | Immobile *(calcolato)* |
| `room_type_id` | → `atrion.master.ancillary.room.type` | sì | Tipo |
| `room_unit_id` | → `atrion.unit` |  | Oggetto del locale: Quando il locale è esso stesso un oggetto, ad es. una cantina del tipo locale accessorio. |
| `sequence` | integer |  | Sequenza |
| `unit_id` | → `atrion.unit` | sì | Oggetto |


### atrion.unit.external.number

atrion: numero esterno di un oggetto. Modulo `atrion_properties`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `company_id` | → `res.company` |  | Ditta |
| `date_end` | date |  | Fino al: Vuoto finché il numero è valido. |
| `date_start` | date |  | Dal |
| `kind_code` | char |  | Codice del tipo: Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. *(calcolato)* |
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
| `company_id` | → `res.company` |  | Ditta |
| `date_end` | date |  | Fino al: Vuoto finché vale la sovrascrittura; dopo vale di nuovo il predefinito. |
| `date_start` | date | sì | Dal |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
| `key_id` | → `atrion.master.allocation.key` | sì | Chiave |
| `note` | char |  | Motivo: Perché il valore differisce dal predefinito. |
| `unit_id` | → `atrion.unit` | sì | Oggetto |
| `value` | float | sì | Valore |


### atrion.property.mortgage

atrion: ipoteca di un immobile. Modulo `atrion_properties`, eredita `atrion.import.mixin`, `atrion.public.id.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `amount` | monetary | sì | Importo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `collateral` | char |  | Pegno immobiliare: Cartella ipotecaria o altra garanzia nel registro fondiario, ad es. cartella ipotecaria registrale CHF 2’000’000, 1° grado. |
| `company_id` | → `res.company` |  | Ditta |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `date_end` | date |  | Fino al: Fine della durata; vuoto per un’ipoteca senza durata fissa. |
| `date_start` | date | sì | Dal |
| `interest_rate` | float |  | Tasso d’interesse (%): Tasso annuo in percento, ad es. 1.85; per un’ipoteca SARON il margine. |
| `lender_id` | → `atrion.party` | sì | Mutuante: Chi presta il denaro, di solito una banca. |
| `mortgage_type_id` | → `atrion.master.mortgage.type` | sì | Tipo |
| `note` | char |  | Osservazione |
| `notice_months` | integer |  | Termine di disdetta (mesi): Per un’ipoteca senza durata fissa, ad es. 3 o 6. |
| `property_id` | → `atrion.property` | sì | Immobile |


## Contratti di locazione

Un contratto vale per un solo oggetto; `main_lease_id` collega per esempio un posteggio all'appartamento. Conduttore, pigione, garanzia locativa, fideiussione e disdetta sono modelli propri con la propria cronologia. `atrion.occupancy` e `atrion.rent.roll` sono viste del database: mostrano ciò che risulta da contratti e oggetti e non si possono scrivere.

### atrion.lease

atrion: contratto di locazione. Modulo `atrion_contracts, atrion_documents, atrion_lease_forms`, eredita `atrion.chosen.mandates.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `atrion.vat.option.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `activated` | boolean |  | È stato attivato: Anche dopo la fine e nell'archivio; una bozza archiviata come tale non è mai decorsa. |
| `active` | boolean |  | Attivo |
| `agreements` | html |  | Accordi particolari |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_document_count` | integer |  | Numero di documenti *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
| `company_id` | → `res.company` |  | Ditta |
| `correspondence_address` | text |  | Indirizzo per le lettere *(calcolato)* |
| `correspondence_contact_for_id` | → `atrion.party` |  | Contatto per le lettere valido per: Il conduttore per il quale è stato scelto il contatto: un conduttore successivo non lo riprende. |
| `correspondence_contact_id` | → `res.partner` |  | Contatto per le lettere |
| `correspondence_to` | selection | sì | Lettere a: L'indirizzo dell'immobile vale dall'inizio alla fine del contratto. |
| `covered_by_deposit_ids` | ⇄ `atrion.lease.deposit` |  | Coperto dalle garanzie |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `date_end` | date |  | Fine della locazione: L’ultimo giorno, non appena noto da una disdetta. |
| `date_fixed_end` | date |  | A tempo determinato fino al: Vuoto: a tempo indeterminato. |
| `date_signed` | date |  | Data del contratto: Quando il contratto è stato firmato. |
| `date_start` | date | sì | Inizio della locazione |
| `deposit_ids` | ⇇ `atrion.lease.deposit` |  | Garanzie locative |
| `deposit_to_release` | boolean |  | Garanzia da liberare *(calcolato)* |
| `family_home` | boolean |  | Abitazione familiare: Abitazione di una famiglia: una disdetta richiede il consenso di entrambi i coniugi o partner ed è notificata a ciascuno (art. 266m e 266n CO). |
| `furnished_room` | boolean |  | Camera ammobiliata: Una camera ammobiliata locata separatamente: bastano due settimane di preavviso (art. 266e CO). |
| `guarantee_ids` | ⇇ `atrion.lease.guarantee` |  | Fideiussioni |
| `initial_form_document_id` | → `documents.document` |  | Modulo archiviato *(calcolato)* |
| `initial_form_first_letting` | boolean |  | Prima locazione: L'oggetto non è mai stato locato: non c'è una pigione precedente. |
| `initial_form_gross` | monetary |  | Pigione lorda sul modulo |
| `initial_form_handed_over_on` | date |  | Consegnato il: Giorno in cui i conduttori hanno ricevuto il modulo ufficiale: al più tardi alla consegna dell'oggetto. |
| `initial_form_improvements` | boolean |  | Aumento per migliorie: La pigione aumenta per migliorie di valore. |
| `initial_form_increase_reason` | text |  | Motivo dell'aumento: Obbligatorio se la pigione iniziale è più alta della precedente, e per una prima locazione. Nella lingua del modulo. |
| `initial_form_late` | boolean |  | Consegnato troppo tardi *(calcolato)* |
| `initial_form_net` | monetary |  | Pigione netta sul modulo |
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
| `initial_form_state` | selection |  | Modulo ufficiale: Modulo ufficiale per la pigione iniziale (art. 270 cpv. 2 CO). Superato: la pigione iniziale è diversa da quella sul modulo archiviato. *(calcolato)* |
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
| `note` | text |  | Osservazione |
| `notice_dates` | char |  | Scadenze di disdetta: Giorni dell’anno per i quali si può disdire, ad es. 31.3., 30.6., 30.9.; vuoto: ogni fine mese. |
| `notice_months` | integer |  | Termine di disdetta (mesi): Proposto dal tipo di contratto. |
| `notice_weeks` | integer |  | Termine di disdetta (settimane): Al posto dei mesi, ad es. per un posteggio. |
| `number` | char |  | Numero: Numero dell’oggetto e numero progressivo, ad es. 12/101-3 per il terzo contratto. Mai assegnato due volte; resta se il numero dell’oggetto cambia. |
| `occupancy_ids` | ⇇ `atrion.occupancy` |  | Occupazione |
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
| `company_id` | → `res.company` |  | Ditta |
| `component_id` | → `atrion.master.rent.component` | sì | Componente |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `rent_id` | → `atrion.lease.rent` | sì | Pigione |
| `sequence` | integer |  | Sequenza |


### atrion.lease.rent.cost

atrion: spesa accessoria indicata in un contratto. Modulo `atrion_contracts`, eredita `atrion.rent.part.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `billing` | selection | sì | Fatturazione: In acconto con conteggio annuale, o a forfait. |
| `company_id` | → `res.company` |  | Ditta |
| `cost_id` | → `atrion.master.ancillary.cost` | sì | Spesa accessoria |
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
| `company_id` | → `res.company` |  | Ditta |
| `covered_lease_ids` | ⇄ `atrion.lease` |  | Copre anche: Contratti collegati a questo che la garanzia copre anche, ad es. quello del posteggio. |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `date_paid` | date |  | Prestata il: Data dell'ultimo pagamento o della garanzia. |
| `date_released` | date |  | Garanzia liberata il |
| `deposit_type` | selection | sì | Tipo: Denaro o cartevalori vanno depositati presso una banca su un conto o deposito intestato al conduttore (art. 257e cpv. 1 CO), anche una garanzia in contanti. |
| `has_linked_leases` | boolean |  | Ha contratti collegati *(calcolato)* |
| `institution_id` | → `atrion.party` |  | Banca o assicurazione |
| `lease_id` | → `atrion.lease` | sì | Contratto di locazione |
| `lease_state` | selection |  | Stato del contratto *(calcolato)* |
| `mandate_id` | → `atrion.mandate` |  | Mandato |
| `note` | text |  | Osservazione |
| `outstanding` | boolean |  | Garanzia in sospeso: Il contratto è in corso o sta per iniziare e la garanzia non è interamente prestata. *(calcolato)* |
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
| `company_id` | → `res.company` |  | Ditta |
| `correction_note` | text |  | Nota di correzione |
| `currency_id` | → `res.currency` |  | Valuta *(calcolato)* |
| `date_end` | date |  | Valido fino al: Ultimo giorno di validità; vuoto finché il periodo è aperto. |
| `date_start` | date | sì | Valido dal |
| `is_current` | boolean |  | Attuale: Valido oggi. *(calcolato)* |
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
| `kind` | selection |  | Tipo |
| `lease_id` | → `atrion.lease` |  | Contratto di locazione |
| `mandate_id` | → `atrion.mandate` |  | Mandato |
| `property_id` | → `atrion.property` |  | Immobile |
| `tenant_id` | → `atrion.party` |  | Conduttore: Il conduttore di oggi; prima dell’inizio il primo, dopo la fine l’ultimo. *(calcolato)* |
| `unit_id` | → `atrion.unit` |  | Oggetto |


### atrion.occupancy

atrion: occupazione di un oggetto. Modulo `atrion_contracts, atrion_properties`, eredita `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_chosen_mandate` | boolean |  | Nei mandati scelti: Appartiene a un mandato selezionato nel selettore di azienda; se nessuno è selezionato, ogni record. *(calcolato)* |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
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
| `canton_id` | → `res.country.state` | sì | Cantone |
| `checksum` | char | sì | SHA-256: Del file ufficiale; un altro non viene usato. |
| `code` | char | sì | Codice: Chiave tecnica fissa; REST, MCP e l'importatore indicano il valore con essa. |
| `delivery` | selection | sì | Fornitura: Se il file è fornito con atrion, deve essere messo sul server finché il Cantone non acconsente, oppure è un modulo proprio di atrion che il Cantone deve approvare. |
| `file_name` | char | sì | Nome del file |
| `file_state` | selection |  | File su questo server *(calcolato)* |
| `language` | selection | sì | Lingua |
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

atrion: tipo di documento. Modulo `atrion_documents`, eredita `atrion.master.locked.mixin`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `allow_building` | boolean |  | Edificio |
| `allow_lease` | boolean |  | Contratto di locazione |
| `allow_mandate` | boolean |  | Mandato |
| `allow_party` | boolean |  | Parte |
| `allow_property` | boolean |  | Immobile |
| `allow_unit` | boolean |  | Oggetto |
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
| `document_type_id` | → `atrion.document.type` | sì | Tipo di documento |
| `has_validity` | boolean |  | Ha una validità: I documenti di questo tipo hanno di solito una scadenza, p. es. un contratto o una polizza. *(calcolato)* |
| `kind` | selection | sì | Tipo di record |
| `notice_days` | integer | sì | Preavviso (giorni): Quanti giorni prima della fine della validità atrion chiede il documento successivo. |
| `sequence` | integer |  | Sequenza |


### atrion.document.gap

atrion: documento mancante. Modulo `atrion_documents`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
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

atrion: domanda di una persona interessata. Modulo `atrion_privacy`, eredita `atrion.archive.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
| `atrion_uuid` | char |  | ID pubblico: UUID con cui REST e MCP indicano questo record; non cambia mai. |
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
| `atrion.master.termination.reason` | motivo della disdetta | no, bloccato |
| `atrion.master.unit.type` | tipo di oggetto | no, bloccato |
| `atrion.master.unit.usage` | utilizzo | no, bloccato |
| `atrion.master.vacancy.reason` | motivo di sfitto | no, bloccato |

Campi comuni:

| Campo | Tipo | Obbligatorio | Significato |
|---|---|---|---|
| `active` | boolean |  | Attivo |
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
| `active` | boolean |  | Attivo |
| `l10n_ch_bfs_number` | integer |  | Numero UST del cantone: Numero del cantone nell'elenco ufficiale dei comuni dell'Ufficio federale di statistica, p. es. 1 per Zurigo. |
| `l10n_ch_canton_name` | char |  | Nome del cantone: Nome del cantone nella lingua dell’utente. Vuoto fuori dalla Svizzera. *(calcolato)* |
| `l10n_ch_district_ids` | ⇇ `l10n_ch.district` |  | Distretti |
| `l10n_ch_emblem_url` | char |  | Stemma del cantone: Percorso dello stemma (SVG). Vuoto fuori dalla Svizzera e finché gli stemmi sono disattivati nelle impostazioni. *(calcolato)* |
| `l10n_ch_municipality_ids` | ⇇ `l10n_ch.municipality` |  | Comuni |


### l10n_ch.locality.run

Aggiornamento delle località o dei comuni svizzeri. Modulo `l10n_ch_locality`.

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
