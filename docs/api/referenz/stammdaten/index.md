---
description: "atrion API-Referenz: Stammdaten. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Stammdaten

Die Auswahllisten. Gesperrte Listen gibt es nur über REST zum Lesen.

<div class="atrion-karten" markdown>
[**master_address_type_search** `GET /master_address_types` Searches master address types by filter, free text and sort.](master_address_type_search.md)
[**master_address_type_read** `GET /master_address_types/{id}` Reads one address type by its id with all fields the API shows.](master_address_type_read.md)
[**master_bank_usage_search** `GET /master_bank_usages` Searches master bank usages by filter, free text and sort.](master_bank_usage_search.md)
[**master_bank_usage_read** `GET /master_bank_usages/{id}` Reads one bank account usage by its id with all fields the API shows.](master_bank_usage_read.md)
[**master_communication_type_search** `GET /master_communication_types` Searches master communication types by filter, free text and sort.](master_communication_type_search.md)
[**master_communication_type_read** `GET /master_communication_types/{id}` Reads one communication type by its id with all fields the API shows.](master_communication_type_read.md)
[**master_community_type_search** `GET /master_community_types` Searches master community types by filter, free text and sort.](master_community_type_search.md)
[**master_community_type_read** `GET /master_community_types/{id}` Reads one kind of community by its id with all fields the API shows.](master_community_type_read.md)
[**master_data_lists** `POST /op/master_data.lists` Returns every master data list of atrion at once: per list its values with id, code, labels in German, French, Italian and English, position and active flag.](master_data_lists.md)
[**master_gender_search** `GET /master_genders` Searches master genders by filter, free text and sort.](master_gender_search.md)
[**master_gender_read** `GET /master_genders/{id}` Reads one gender by its id with all fields the API shows.](master_gender_read.md)
[**master_industry_search** `GET /master_industries` Searches master industries by filter, free text and sort.](master_industry_search.md)
[**master_industry_create** `POST /master_industries` Creates a industry or occupation.](master_industry_create.md)
[**master_industry_read** `GET /master_industries/{id}` Reads one industry or occupation by its id with all fields the API shows.](master_industry_read.md)
[**master_industry_update** `PATCH /master_industries/{id}` Changes fields of a industry or occupation.](master_industry_update.md)
[**master_industry_archive** `POST /master_industries/{id}/archive` Archives a industry or occupation.](master_industry_archive.md)
[**master_legal_form_search** `GET /master_legal_forms` Searches master legal forms by filter, free text and sort.](master_legal_form_search.md)
[**master_legal_form_read** `GET /master_legal_forms/{id}` Reads one legal form by its id with all fields the API shows.](master_legal_form_read.md)
[**master_management_scope_search** `GET /master_management_scopes` Searches master management scopes by filter, free text and sort.](master_management_scope_search.md)
[**master_management_scope_read** `GET /master_management_scopes/{id}` Reads one kind of management by its id with all fields the API shows.](master_management_scope_read.md)
[**master_management_unit_search** `GET /master_management_units` Searches master management units by filter, free text and sort.](master_management_unit_search.md)
[**master_management_unit_create** `POST /master_management_units` Creates a management unit.](master_management_unit_create.md)
[**master_management_unit_read** `GET /master_management_units/{id}` Reads one management unit by its id with all fields the API shows.](master_management_unit_read.md)
[**master_management_unit_update** `PATCH /master_management_units/{id}` Changes fields of a management unit.](master_management_unit_update.md)
[**master_management_unit_archive** `POST /master_management_units/{id}/archive` Archives a management unit.](master_management_unit_archive.md)
[**master_mandate_state_search** `GET /master_mandate_states` Searches master mandate states by filter, free text and sort.](master_mandate_state_search.md)
[**master_mandate_state_read** `GET /master_mandate_states/{id}` Reads one mandate status by its id with all fields the API shows.](master_mandate_state_read.md)
[**master_mandate_type_search** `GET /master_mandate_types` Searches master mandate types by filter, free text and sort.](master_mandate_type_search.md)
[**master_mandate_type_read** `GET /master_mandate_types/{id}` Reads one mandate type by its id with all fields the API shows.](master_mandate_type_read.md)
[**master_marital_status_search** `GET /master_marital_statuses` Searches master marital statuses by filter, free text and sort.](master_marital_status_search.md)
[**master_marital_status_read** `GET /master_marital_statuses/{id}` Reads one marital status by its id with all fields the API shows.](master_marital_status_read.md)
[**master_membership_end_reason_search** `GET /master_membership_end_reasons` Searches master membership end reasons by filter, free text and sort.](master_membership_end_reason_search.md)
[**master_membership_end_reason_read** `GET /master_membership_end_reasons/{id}` Reads one membership end reason by its id with all fields the API shows.](master_membership_end_reason_read.md)
[**master_membership_role_search** `GET /master_membership_roles` Searches master membership roles by filter, free text and sort.](master_membership_role_search.md)
[**master_membership_role_read** `GET /master_membership_roles/{id}` Reads one membership role by its id with all fields the API shows.](master_membership_role_read.md)
[**master_notification_channel_search** `GET /master_notification_channels` Searches master notification channels by filter, free text and sort.](master_notification_channel_search.md)
[**master_notification_channel_read** `GET /master_notification_channels/{id}` Reads one notification channel by its id with all fields the API shows.](master_notification_channel_read.md)
[**master_party_type_search** `GET /master_party_types` Searches master party types by filter, free text and sort.](master_party_type_search.md)
[**master_party_type_read** `GET /master_party_types/{id}` Reads one party type by its id with all fields the API shows.](master_party_type_read.md)
[**master_region_search** `GET /master_regions` Searches master regions by filter, free text and sort.](master_region_search.md)
[**master_region_create** `POST /master_regions` Creates a region.](master_region_create.md)
[**master_region_read** `GET /master_regions/{id}` Reads one region by its id with all fields the API shows.](master_region_read.md)
[**master_region_update** `PATCH /master_regions/{id}` Changes fields of a region.](master_region_update.md)
[**master_region_archive** `POST /master_regions/{id}/archive` Archives a region.](master_region_archive.md)
[**master_residence_permit_search** `GET /master_residence_permits` Searches master residence permits by filter, free text and sort.](master_residence_permit_search.md)
[**master_residence_permit_read** `GET /master_residence_permits/{id}` Reads one residence permit by its id with all fields the API shows.](master_residence_permit_read.md)
[**master_termination_reason_search** `GET /master_termination_reasons` Searches master termination reasons by filter, free text and sort.](master_termination_reason_search.md)
[**master_termination_reason_read** `GET /master_termination_reasons/{id}` Reads one termination reason by its id with all fields the API shows.](master_termination_reason_read.md)
</div>
