---
description: "Alle MCP-Werkzeuge von atrion mit Bereich, Art und Recht, erzeugt aus der OpenAPI-Beschreibung."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# MCP-Werkzeuge

atrion bietet 54 Werkzeuge. Jedes entspricht einer Operation der REST-API mit denselben Eingabefeldern; die Felder stehen in der [API-Referenz](../api/referenz/index.md). Ein Werkzeug sieht nur, wer das Recht dafür hat. Mit einem Schlüssel «nur lesen» erscheinen nur die lesenden Werkzeuge.

| Werkzeug | Bereich | Art | Recht | Was es tut |
|---|---|---|---|---|
| `mandate_activate` | Mandate | schreibend | atrion Administrator | Activates a mandate in draft after checking its basic data (name, address, start). ([REST](../api/referenz/mandate/mandate_activate.md)) |
| `mandate_archive` | Mandate | schreibend | atrion Administrator | Archives a mandate. ([REST](../api/referenz/mandate/mandate_archive.md)) |
| `mandate_create` | Mandate | schreibend | atrion User | Creates a mandate. ([REST](../api/referenz/mandate/mandate_create.md)) |
| `mandate_reactivate` | Mandate | schreibend | atrion Administrator | Takes back a termination, or brings an archived mandate back to active. ([REST](../api/referenz/mandate/mandate_reactivate.md)) |
| `mandate_read` | Mandate | lesend | atrion User | Reads one mandate by its id with all fields the API shows. ([REST](../api/referenz/mandate/mandate_read.md)) |
| `mandate_search` | Mandate | lesend | atrion User | Searches mandates by filter, free text and sort. ([REST](../api/referenz/mandate/mandate_search.md)) |
| `mandate_terminate` | Mandate | schreibend | atrion Administrator | Terminates an active mandate: it stays active until date_end. ([REST](../api/referenz/mandate/mandate_terminate.md)) |
| `mandate_update` | Mandate | schreibend | atrion User | Changes fields of a mandate. ([REST](../api/referenz/mandate/mandate_update.md)) |
| `party_archive` | Parteien und Mitgliedschaften | schreibend | atrion Administrator | Archives a party. ([REST](../api/referenz/parteien/party_archive.md)) |
| `party_create` | Parteien und Mitgliedschaften | schreibend | atrion User | Creates a party. ([REST](../api/referenz/parteien/party_create.md)) |
| `party_find_duplicates` | Parteien und Mitgliedschaften | lesend | atrion User | Finds possible duplicates before creating: contacts by normalised name with postcode, date of birth or UID, and communities with the same members. ([REST](../api/referenz/parteien/party_find_duplicates.md)) |
| `party_move` | Parteien und Mitgliedschaften | schreibend | atrion User | Moves a party to a new address from a date on. ([REST](../api/referenz/parteien/party_move.md)) |
| `party_read` | Parteien und Mitgliedschaften | lesend | atrion User | Reads one party by its id with all fields the API shows. ([REST](../api/referenz/parteien/party_read.md)) |
| `party_search` | Parteien und Mitgliedschaften | lesend | atrion User | Searches parties by filter, free text and sort. ([REST](../api/referenz/parteien/party_search.md)) |
| `party_update` | Parteien und Mitgliedschaften | schreibend | atrion User | Changes fields of a party. ([REST](../api/referenz/parteien/party_update.md)) |
| `membership_correct` | Parteien und Mitgliedschaften | schreibend | atrion Administrator | Corrects dates, share or role of a membership afterwards, with a required note. ([REST](../api/referenz/parteien/membership_correct.md)) |
| `membership_create` | Parteien und Mitgliedschaften | schreibend | atrion User | Creates a membership. ([REST](../api/referenz/parteien/membership_create.md)) |
| `membership_end` | Parteien und Mitgliedschaften | schreibend | atrion User | Ends a membership on a date with a reason. ([REST](../api/referenz/parteien/membership_end.md)) |
| `membership_read` | Parteien und Mitgliedschaften | lesend | atrion User | Reads one membership by its id with all fields the API shows. ([REST](../api/referenz/parteien/membership_read.md)) |
| `membership_search` | Parteien und Mitgliedschaften | lesend | atrion User | Searches memberships by filter, free text and sort. ([REST](../api/referenz/parteien/membership_search.md)) |
| `contact_archive` | Kontakte und Adressen | schreibend | atrion Administrator | Archives a contact. ([REST](../api/referenz/kontakte/contact_archive.md)) |
| `contact_create` | Kontakte und Adressen | schreibend | atrion User | Creates a contact. ([REST](../api/referenz/kontakte/contact_create.md)) |
| `contact_move` | Kontakte und Adressen | schreibend | atrion User | Moves a contact to a new main address from a date on. ([REST](../api/referenz/kontakte/contact_move.md)) |
| `contact_read` | Kontakte und Adressen | lesend | atrion User | Reads one contact by its id with all fields the API shows. ([REST](../api/referenz/kontakte/contact_read.md)) |
| `contact_search` | Kontakte und Adressen | lesend | atrion User | Searches contacts by filter, free text and sort. ([REST](../api/referenz/kontakte/contact_search.md)) |
| `contact_update` | Kontakte und Adressen | schreibend | atrion User | Changes fields of a contact. ([REST](../api/referenz/kontakte/contact_update.md)) |
| `address_archive` | Kontakte und Adressen | schreibend | atrion User | Archives a address. ([REST](../api/referenz/kontakte/address_archive.md)) |
| `address_create` | Kontakte und Adressen | schreibend | atrion User | Creates a address. ([REST](../api/referenz/kontakte/address_create.md)) |
| `address_read` | Kontakte und Adressen | lesend | atrion User | Reads one address by its id with all fields the API shows. ([REST](../api/referenz/kontakte/address_read.md)) |
| `address_search` | Kontakte und Adressen | lesend | atrion User | Searches addresses by filter, free text and sort. ([REST](../api/referenz/kontakte/address_search.md)) |
| `address_update` | Kontakte und Adressen | schreibend | atrion User | Changes fields of a address. ([REST](../api/referenz/kontakte/address_update.md)) |
| `import_run_finish` | Import | schreibend | atrion User | Finishes a running import run and stores its report: counts per kind of data, no personal data. ([REST](../api/referenz/import/import_run_finish.md)) |
| `import_run_read` | Import | lesend | atrion User | Reads one import run by its id with all fields the API shows. ([REST](../api/referenz/import/import_run_read.md)) |
| `import_run_revert` | Import | schreibend | atrion Administrator | Deletes the records one import run created (memberships, mandates with their company, parties, settings, communications, bank accounts, addresses, contacts), in reverse load order. ([REST](../api/referenz/import/import_run_revert.md)) |
| `import_run_search` | Import | lesend | atrion User | Searches import runs by filter, free text and sort. ([REST](../api/referenz/import/import_run_search.md)) |
| `import_run_start` | Import | schreibend | atrion User | Starts a run of the atrion importer and returns its id. ([REST](../api/referenz/import/import_run_start.md)) |
| `data_go_live` | Import | schreibend | atrion Administrator | Ends the takeover of the legacy data: once and irreversibly. ([REST](../api/referenz/import/data_go_live.md)) |
| `data_reset` | Import | schreibend | atrion Administrator | Deletes all business data of atrion before go-live: memberships, mandates with their company, parties, contacts with addresses, communications and bank accounts, and the management units, regions and industries the import brought. ([REST](../api/referenz/import/data_reset.md)) |
| `data_status` | Import | lesend | atrion User | Tells whether atrion is live (data.go_live done), and since when; before it data can be reset. ([REST](../api/referenz/import/data_status.md)) |
| `master_industry_archive` | Stammdaten | schreibend | atrion Administrator | Archives a industry or occupation. ([REST](../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | Stammdaten | schreibend | atrion Administrator | Creates a industry or occupation. ([REST](../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | Stammdaten | lesend | atrion User | Reads one industry or occupation by its id with all fields the API shows. ([REST](../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | Stammdaten | lesend | atrion User | Searches master industries by filter, free text and sort. ([REST](../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | Stammdaten | schreibend | atrion Administrator | Changes fields of a industry or occupation. ([REST](../api/referenz/stammdaten/master_industry_update.md)) |
| `master_management_unit_archive` | Stammdaten | schreibend | atrion Administrator | Archives a management unit. ([REST](../api/referenz/stammdaten/master_management_unit_archive.md)) |
| `master_management_unit_create` | Stammdaten | schreibend | atrion Administrator | Creates a management unit. ([REST](../api/referenz/stammdaten/master_management_unit_create.md)) |
| `master_management_unit_read` | Stammdaten | lesend | atrion User | Reads one management unit by its id with all fields the API shows. ([REST](../api/referenz/stammdaten/master_management_unit_read.md)) |
| `master_management_unit_search` | Stammdaten | lesend | atrion User | Searches master management units by filter, free text and sort. ([REST](../api/referenz/stammdaten/master_management_unit_search.md)) |
| `master_management_unit_update` | Stammdaten | schreibend | atrion Administrator | Changes fields of a management unit. ([REST](../api/referenz/stammdaten/master_management_unit_update.md)) |
| `master_region_archive` | Stammdaten | schreibend | atrion Administrator | Archives a region. ([REST](../api/referenz/stammdaten/master_region_archive.md)) |
| `master_region_create` | Stammdaten | schreibend | atrion Administrator | Creates a region. ([REST](../api/referenz/stammdaten/master_region_create.md)) |
| `master_region_read` | Stammdaten | lesend | atrion User | Reads one region by its id with all fields the API shows. ([REST](../api/referenz/stammdaten/master_region_read.md)) |
| `master_region_search` | Stammdaten | lesend | atrion User | Searches master regions by filter, free text and sort. ([REST](../api/referenz/stammdaten/master_region_search.md)) |
| `master_region_update` | Stammdaten | schreibend | atrion Administrator | Changes fields of a region. ([REST](../api/referenz/stammdaten/master_region_update.md)) |
