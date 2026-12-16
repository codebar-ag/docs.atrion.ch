---
description: "Riferimento dell'API di atrion: Dati di base. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Dati di base

Gli elenchi di selezione. Gli elenchi bloccati sono disponibili solo in lettura tramite REST.

<div class="atrion-karten" markdown>
[**bank_search** `GET /banks` Cerca le banche dell'anagrafica bancaria per filtro, testo libero e ordinamento.](bank_search.md)
[**bank_read** `GET /banks/{id}` Legge una banca dell'anagrafica bancaria tramite il suo id, con tutti i campi che l'API mostra.](bank_read.md)
[**master_address_type_search** `GET /master_address_types` Cerca i tipi di indirizzo per filtro, testo libero e ordinamento.](master_address_type_search.md)
[**master_address_type_read** `GET /master_address_types/{id}` Legge un tipo di indirizzo tramite il suo id, con tutti i campi che l'API mostra.](master_address_type_read.md)
[**master_bank_usage_search** `GET /master_bank_usages` Cerca gli usi del conto bancario per filtro, testo libero e ordinamento.](master_bank_usage_search.md)
[**master_bank_usage_read** `GET /master_bank_usages/{id}` Legge un uso del conto bancario tramite il suo id, con tutti i campi che l'API mostra.](master_bank_usage_read.md)
[**master_communication_type_search** `GET /master_communication_types` Cerca i tipi di comunicazione per filtro, testo libero e ordinamento.](master_communication_type_search.md)
[**master_communication_type_read** `GET /master_communication_types/{id}` Legge un tipo di comunicazione tramite il suo id, con tutti i campi che l'API mostra.](master_communication_type_read.md)
[**master_community_type_search** `GET /master_community_types` Cerca i tipi di comunione per filtro, testo libero e ordinamento.](master_community_type_search.md)
[**master_community_type_read** `GET /master_community_types/{id}` Legge un tipo di comunione tramite il suo id, con tutti i campi che l'API mostra.](master_community_type_read.md)
[**bank_lookup_iban** `POST /op/bank.lookup_iban` Trova la banca di un IBAN svizzero o del Liechtenstein nell'anagrafica bancaria di SIX: la voce del suo IID, la banca i cui dati valgono (la succeditrice di una banca fusa, la titolare di un QR-IID) e un avviso per QR-IBAN e banche fuse, non valide o sconosciute.](bank_lookup_iban.md)
[**master_data_lists** `POST /op/master_data.lists` Restituisce tutti gli elenchi di dati di base di atrion in una volta: per elenco i suoi valori con id, codice, etichette in tedesco, francese, italiano e inglese, posizione e indicatore attivo.](master_data_lists.md)
[**zefix_lookup** `POST /op/zefix.lookup` I dettagli di una voce ZEFIX tramite il suo IDI, con l'indirizzo della sede.](zefix_lookup.md)
[**zefix_search** `POST /op/zefix.search` Cerca in ZEFIX, l'indice centrale delle ditte dei registri di commercio svizzeri, per nome o IDI.](zefix_search.md)
[**master_gender_search** `GET /master_genders` Cerca i sessi per filtro, testo libero e ordinamento.](master_gender_search.md)
[**master_gender_read** `GET /master_genders/{id}` Legge un sesso tramite il suo id, con tutti i campi che l'API mostra.](master_gender_read.md)
[**master_industry_search** `GET /master_industries` Cerca i rami e le professioni per filtro, testo libero e ordinamento.](master_industry_search.md)
[**master_industry_create** `POST /master_industries` Crea un ramo o una professione.](master_industry_create.md)
[**master_industry_read** `GET /master_industries/{id}` Legge un ramo o una professione tramite il suo id, con tutti i campi che l'API mostra.](master_industry_read.md)
[**master_industry_update** `PATCH /master_industries/{id}` Modifica campi del ramo o della professione.](master_industry_update.md)
[**master_industry_archive** `POST /master_industries/{id}/archive` Archivia un ramo o una professione.](master_industry_archive.md)
[**master_legal_form_search** `GET /master_legal_forms` Cerca le forme giuridiche per filtro, testo libero e ordinamento.](master_legal_form_search.md)
[**master_legal_form_read** `GET /master_legal_forms/{id}` Legge una forma giuridica tramite il suo id, con tutti i campi che l'API mostra.](master_legal_form_read.md)
[**master_management_scope_search** `GET /master_management_scopes` Cerca i tipi di amministrazione per filtro, testo libero e ordinamento.](master_management_scope_search.md)
[**master_management_scope_read** `GET /master_management_scopes/{id}` Legge un tipo di amministrazione tramite il suo id, con tutti i campi che l'API mostra.](master_management_scope_read.md)
[**master_mandate_state_search** `GET /master_mandate_states` Cerca gli stati del mandato per filtro, testo libero e ordinamento.](master_mandate_state_search.md)
[**master_mandate_state_read** `GET /master_mandate_states/{id}` Legge uno stato del mandato tramite il suo id, con tutti i campi che l'API mostra.](master_mandate_state_read.md)
[**master_mandate_type_search** `GET /master_mandate_types` Cerca i tipi di mandato per filtro, testo libero e ordinamento.](master_mandate_type_search.md)
[**master_mandate_type_read** `GET /master_mandate_types/{id}` Legge un tipo di mandato tramite il suo id, con tutti i campi che l'API mostra.](master_mandate_type_read.md)
[**master_marital_status_search** `GET /master_marital_statuses` Cerca gli stati civili per filtro, testo libero e ordinamento.](master_marital_status_search.md)
[**master_marital_status_read** `GET /master_marital_statuses/{id}` Legge uno stato civile tramite il suo id, con tutti i campi che l'API mostra.](master_marital_status_read.md)
[**master_membership_end_reason_search** `GET /master_membership_end_reasons` Cerca i motivi della fine dell'appartenenza per filtro, testo libero e ordinamento.](master_membership_end_reason_search.md)
[**master_membership_end_reason_read** `GET /master_membership_end_reasons/{id}` Legge un motivo della fine dell'appartenenza tramite il suo id, con tutti i campi che l'API mostra.](master_membership_end_reason_read.md)
[**master_membership_role_search** `GET /master_membership_roles` Cerca i ruoli nelle parti per filtro, testo libero e ordinamento.](master_membership_role_search.md)
[**master_membership_role_read** `GET /master_membership_roles/{id}` Legge un ruolo nella parte tramite il suo id, con tutti i campi che l'API mostra.](master_membership_role_read.md)
[**master_notification_channel_search** `GET /master_notification_channels` Cerca i canali di notifica per filtro, testo libero e ordinamento.](master_notification_channel_search.md)
[**master_notification_channel_read** `GET /master_notification_channels/{id}` Legge un canale di notifica tramite il suo id, con tutti i campi che l'API mostra.](master_notification_channel_read.md)
[**master_party_type_search** `GET /master_party_types` Cerca i tipi di parte per filtro, testo libero e ordinamento.](master_party_type_search.md)
[**master_party_type_read** `GET /master_party_types/{id}` Legge un tipo di parte tramite il suo id, con tutti i campi che l'API mostra.](master_party_type_read.md)
[**master_residence_permit_search** `GET /master_residence_permits` Cerca i permessi per stranieri per filtro, testo libero e ordinamento.](master_residence_permit_search.md)
[**master_residence_permit_read** `GET /master_residence_permits/{id}` Legge un permesso per stranieri tramite il suo id, con tutti i campi che l'API mostra.](master_residence_permit_read.md)
[**master_termination_reason_search** `GET /master_termination_reasons` Cerca i motivi della disdetta per filtro, testo libero e ordinamento.](master_termination_reason_search.md)
[**master_termination_reason_read** `GET /master_termination_reasons/{id}` Legge un motivo della disdetta tramite il suo id, con tutti i campi che l'API mostra.](master_termination_reason_read.md)
[**municipality_search** `GET /municipalities` Cerca i comuni per filtro, testo libero e ordinamento.](municipality_search.md)
[**municipality_read** `GET /municipalities/{id}` Legge un comune tramite il suo id, con tutti i campi che l'API mostra.](municipality_read.md)
[**postal_code_search** `GET /postal_codes` Cerca i numeri postali per filtro, testo libero e ordinamento.](postal_code_search.md)
[**postal_code_read** `GET /postal_codes/{id}` Legge un numero postale tramite il suo id, con tutti i campi che l'API mostra.](postal_code_read.md)
</div>
