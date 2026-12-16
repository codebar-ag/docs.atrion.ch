---
description: "atrion API-Referenz: Stammdaten. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Stammdaten

Die Auswahllisten. Gesperrte Listen gibt es nur über REST zum Lesen.

<div class="atrion-karten" markdown>
[**bank_search** `GET /banks` Sucht Banken des Bankenstamms nach Filter, Freitext und Sortierung.](bank_search.md)
[**bank_read** `GET /banks/{id}` Liest eine Bank des Bankenstamms über die Id, mit allen Feldern, die die API zeigt.](bank_read.md)
[**master_address_type_search** `GET /master_address_types` Sucht Adressarten nach Filter, Freitext und Sortierung.](master_address_type_search.md)
[**master_address_type_read** `GET /master_address_types/{id}` Liest eine Adressart über die Id, mit allen Feldern, die die API zeigt.](master_address_type_read.md)
[**master_bank_usage_search** `GET /master_bank_usages` Sucht Kontoverwendungen nach Filter, Freitext und Sortierung.](master_bank_usage_search.md)
[**master_bank_usage_read** `GET /master_bank_usages/{id}` Liest eine Kontoverwendung über die Id, mit allen Feldern, die die API zeigt.](master_bank_usage_read.md)
[**master_communication_type_search** `GET /master_communication_types` Sucht Kommunikationsarten nach Filter, Freitext und Sortierung.](master_communication_type_search.md)
[**master_communication_type_read** `GET /master_communication_types/{id}` Liest eine Kommunikationsart über die Id, mit allen Feldern, die die API zeigt.](master_communication_type_read.md)
[**master_community_type_search** `GET /master_community_types` Sucht Arten der Gemeinschaft nach Filter, Freitext und Sortierung.](master_community_type_search.md)
[**master_community_type_read** `GET /master_community_types/{id}` Liest eine Art der Gemeinschaft über die Id, mit allen Feldern, die die API zeigt.](master_community_type_read.md)
[**bank_lookup_iban** `POST /op/bank.lookup_iban` Findet die Bank einer Schweizer oder Liechtensteiner IBAN im Bankenstamm von SIX: den Eintrag ihrer IID, die Bank, deren Angaben gelten (die Nachfolgerin einer fusionierten Bank, die Inhaberin einer QR-IID), und einen Hinweis für QR-IBAN sowie fusionierte, ungültige und unbekannte Banken.](bank_lookup_iban.md)
[**master_data_lists** `POST /op/master_data.lists` Gibt alle Stammdatenlisten von atrion auf einmal zurück: je Liste ihre Werte mit Id, Code, Bezeichnungen auf Deutsch, Französisch, Italienisch und Englisch, Position und Aktiv-Kennzeichen.](master_data_lists.md)
[**zefix_lookup** `POST /op/zefix.lookup` Die Angaben eines ZEFIX-Eintrags nach seiner UID, mit der Rechtsdomiziladresse.](zefix_lookup.md)
[**zefix_search** `POST /op/zefix.search` Sucht in ZEFIX, dem zentralen Firmenindex der Schweizer Handelsregister, nach Name oder UID.](zefix_search.md)
[**master_gender_search** `GET /master_genders` Sucht Geschlechter nach Filter, Freitext und Sortierung.](master_gender_search.md)
[**master_gender_read** `GET /master_genders/{id}` Liest ein Geschlecht über die Id, mit allen Feldern, die die API zeigt.](master_gender_read.md)
[**master_industry_search** `GET /master_industries` Sucht Branchen und Berufe nach Filter, Freitext und Sortierung.](master_industry_search.md)
[**master_industry_create** `POST /master_industries` Legt eine Branche oder einen Beruf an.](master_industry_create.md)
[**master_industry_read** `GET /master_industries/{id}` Liest eine Branche oder einen Beruf über die Id, mit allen Feldern, die die API zeigt.](master_industry_read.md)
[**master_industry_update** `PATCH /master_industries/{id}` Ändert Felder der Branche oder des Berufs.](master_industry_update.md)
[**master_industry_archive** `POST /master_industries/{id}/archive` Archiviert eine Branche oder einen Beruf.](master_industry_archive.md)
[**master_legal_form_search** `GET /master_legal_forms` Sucht Rechtsformen nach Filter, Freitext und Sortierung.](master_legal_form_search.md)
[**master_legal_form_read** `GET /master_legal_forms/{id}` Liest eine Rechtsform über die Id, mit allen Feldern, die die API zeigt.](master_legal_form_read.md)
[**master_management_scope_search** `GET /master_management_scopes` Sucht Verwaltungsarten nach Filter, Freitext und Sortierung.](master_management_scope_search.md)
[**master_management_scope_read** `GET /master_management_scopes/{id}` Liest eine Verwaltungsart über die Id, mit allen Feldern, die die API zeigt.](master_management_scope_read.md)
[**master_mandate_state_search** `GET /master_mandate_states` Sucht Mandatsstatus nach Filter, Freitext und Sortierung.](master_mandate_state_search.md)
[**master_mandate_state_read** `GET /master_mandate_states/{id}` Liest einen Mandatsstatus über die Id, mit allen Feldern, die die API zeigt.](master_mandate_state_read.md)
[**master_mandate_type_search** `GET /master_mandate_types` Sucht Mandatsarten nach Filter, Freitext und Sortierung.](master_mandate_type_search.md)
[**master_mandate_type_read** `GET /master_mandate_types/{id}` Liest eine Mandatsart über die Id, mit allen Feldern, die die API zeigt.](master_mandate_type_read.md)
[**master_marital_status_search** `GET /master_marital_statuses` Sucht Zivilstände nach Filter, Freitext und Sortierung.](master_marital_status_search.md)
[**master_marital_status_read** `GET /master_marital_statuses/{id}` Liest einen Zivilstand über die Id, mit allen Feldern, die die API zeigt.](master_marital_status_read.md)
[**master_membership_end_reason_search** `GET /master_membership_end_reasons` Sucht Gründe für das Ende von Mitgliedschaften nach Filter, Freitext und Sortierung.](master_membership_end_reason_search.md)
[**master_membership_end_reason_read** `GET /master_membership_end_reasons/{id}` Liest einen Grund für das Ende einer Mitgliedschaft über die Id, mit allen Feldern, die die API zeigt.](master_membership_end_reason_read.md)
[**master_membership_role_search** `GET /master_membership_roles` Sucht Rollen in Parteien nach Filter, Freitext und Sortierung.](master_membership_role_search.md)
[**master_membership_role_read** `GET /master_membership_roles/{id}` Liest eine Rolle in der Partei über die Id, mit allen Feldern, die die API zeigt.](master_membership_role_read.md)
[**master_notification_channel_search** `GET /master_notification_channels` Sucht Zustellwege nach Filter, Freitext und Sortierung.](master_notification_channel_search.md)
[**master_notification_channel_read** `GET /master_notification_channels/{id}` Liest einen Zustellweg über die Id, mit allen Feldern, die die API zeigt.](master_notification_channel_read.md)
[**master_party_type_search** `GET /master_party_types` Sucht Parteiarten nach Filter, Freitext und Sortierung.](master_party_type_search.md)
[**master_party_type_read** `GET /master_party_types/{id}` Liest eine Parteiart über die Id, mit allen Feldern, die die API zeigt.](master_party_type_read.md)
[**master_residence_permit_search** `GET /master_residence_permits` Sucht Ausländerausweise nach Filter, Freitext und Sortierung.](master_residence_permit_search.md)
[**master_residence_permit_read** `GET /master_residence_permits/{id}` Liest einen Ausländerausweis über die Id, mit allen Feldern, die die API zeigt.](master_residence_permit_read.md)
[**master_termination_reason_search** `GET /master_termination_reasons` Sucht Kündigungsgründe nach Filter, Freitext und Sortierung.](master_termination_reason_search.md)
[**master_termination_reason_read** `GET /master_termination_reasons/{id}` Liest einen Kündigungsgrund über die Id, mit allen Feldern, die die API zeigt.](master_termination_reason_read.md)
[**municipality_search** `GET /municipalities` Sucht Gemeinden nach Filter, Freitext und Sortierung.](municipality_search.md)
[**municipality_read** `GET /municipalities/{id}` Liest eine Gemeinde über die Id, mit allen Feldern, die die API zeigt.](municipality_read.md)
[**postal_code_search** `GET /postal_codes` Sucht Postleitzahlen nach Filter, Freitext und Sortierung.](postal_code_search.md)
[**postal_code_read** `GET /postal_codes/{id}` Liest eine Postleitzahl über die Id, mit allen Feldern, die die API zeigt.](postal_code_read.md)
</div>
