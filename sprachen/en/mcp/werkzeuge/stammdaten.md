---
description: "atrion MCP tools for Master data: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Master data

The selection lists. Locked lists are only available for reading through REST. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `bank_read` | reading | atrion User | Reads one bank of the bank master by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/bank_read.md)) |
| `bank_search` | reading | atrion User | Searches banks by filter, free text and sort. ([REST](../../api/referenz/stammdaten/bank_search.md)) |
| `document_type_read` | reading | atrion User | Reads one document type by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/document_type_read.md)) |
| `document_type_search` | reading | atrion User | Searches document types by filter, free text and sort. ([REST](../../api/referenz/stammdaten/document_type_search.md)) |
| `house_knowledge_archive` | writing | atrion Administrator | Archives a text of the house knowledge. ([REST](../../api/referenz/stammdaten/house_knowledge_archive.md)) |
| `house_knowledge_create` | writing | atrion Administrator | Creates a text of the house knowledge. ([REST](../../api/referenz/stammdaten/house_knowledge_create.md)) |
| `house_knowledge_delete_mistake` | writing | atrion Administrator | Deletes a text of the house knowledge captured by mistake, for good: nothing refers to it; answers given before keep their short quote. ([REST](../../api/referenz/stammdaten/house_knowledge_delete_mistake.md)) |
| `house_knowledge_read` | reading | atrion Administrator | Reads one text of the house knowledge by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/house_knowledge_read.md)) |
| `house_knowledge_search` | reading | atrion Administrator | Searches house knowledge by filter, free text and sort. ([REST](../../api/referenz/stammdaten/house_knowledge_search.md)) |
| `house_knowledge_update` | writing | atrion Administrator | Changes fields of a text of the house knowledge. ([REST](../../api/referenz/stammdaten/house_knowledge_update.md)) |
| `inbox_configure` | writing | base.group_system | Changes the e-mail address of the inbox and whose e-mails it takes. ([REST](../../api/referenz/stammdaten/inbox_configure.md)) |
| `inbox_settings` | reading | base.group_system | Shows the e-mail address of the inbox and whose e-mails it takes. ([REST](../../api/referenz/stammdaten/inbox_settings.md)) |
| `mandate_bank_account_confirm` | writing | account.group_validate_bank_account | Confirms an account of a mandate as genuine, so that Odoo posts invoices with it: compare the IBAN with a document of the bank first and give the one compared. ([REST](../../api/referenz/stammdaten/mandate_bank_account_confirm.md)) |
| `mandate_bank_account_read` | reading | atrion User | Reads one bank account of a mandate by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/mandate_bank_account_read.md)) |
| `mandate_bank_account_search` | reading | atrion User | Searches mandate bank accounts by filter, free text and sort. ([REST](../../api/referenz/stammdaten/mandate_bank_account_search.md)) |
| `address_check` | reading | atrion User | Checks addresses against the street directory of Swiss Post: postcode, street and house number, tolerant of abbreviations (Str., St.), accents and small typos, with the spelling Swiss Post uses. ([REST](../../api/referenz/stammdaten/address_check.md)) |
| `bank_lookup_iban` | reading | atrion User | Finds the bank of a Swiss or Liechtenstein IBAN in the SIX bank master: the entry of its IID, the bank whose details apply (the successor of a merged bank, the owner of a QR-IID) and a notice for QR-IBANs, merged, invalid and unknown banks. ([REST](../../api/referenz/stammdaten/bank_lookup_iban.md)) |
| `master_data_lists` | reading | atrion User | Returns every master data list of atrion at once: per list its values with id, code, labels in German, French, Italian and English, position and active flag. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `rent_index_lookup` | reading | atrion User | The two figures a rent in Switzerland is based on, for one day: the mortgage reference interest rate in force and the last published consumer price index. ([REST](../../api/referenz/stammdaten/rent_index_lookup.md)) |
| `zefix_lookup` | reading | atrion User | The details of one ZEFIX entry by its UID, with the legal address and, for a company taken over, its successors. ([REST](../../api/referenz/stammdaten/zefix_lookup.md)) |
| `zefix_search` | reading | atrion User | Searches ZEFIX, the central business name index of the Swiss commercial registers, by name or UID. ([REST](../../api/referenz/stammdaten/zefix_search.md)) |
| `master_industry_archive` | writing | atrion Administrator | Archives an industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | writing | atrion Administrator | Creates an industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | reading | atrion User | Reads one industry or occupation by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | reading | atrion User | Searches master industries by filter, free text and sort. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | writing | atrion Administrator | Changes fields of an industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
| `master_team_role_archive` | writing | atrion Administrator | Archives a role in a team. ([REST](../../api/referenz/stammdaten/master_team_role_archive.md)) |
| `master_team_role_create` | writing | atrion Administrator | Creates a role in a team. ([REST](../../api/referenz/stammdaten/master_team_role_create.md)) |
| `master_team_role_read` | reading | atrion User | Reads one role in a team by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/master_team_role_read.md)) |
| `master_team_role_search` | reading | atrion User | Searches master team roles by filter, free text and sort. ([REST](../../api/referenz/stammdaten/master_team_role_search.md)) |
| `master_team_role_update` | writing | atrion Administrator | Changes fields of a role in a team. ([REST](../../api/referenz/stammdaten/master_team_role_update.md)) |
| `municipality_read` | reading | atrion User | Reads one municipality by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/municipality_read.md)) |
| `municipality_search` | reading | atrion User | Searches municipalities by filter, free text and sort. ([REST](../../api/referenz/stammdaten/municipality_search.md)) |
| `postal_code_read` | reading | atrion User | Reads one postal code by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/postal_code_read.md)) |
| `postal_code_search` | reading | atrion User | Searches postal codes by filter, free text and sort. ([REST](../../api/referenz/stammdaten/postal_code_search.md)) |
| `street_read` | reading | atrion User | Reads one street of Swiss Post by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/street_read.md)) |
| `street_search` | reading | atrion User | Searches streets by filter, free text and sort. ([REST](../../api/referenz/stammdaten/street_search.md)) |
