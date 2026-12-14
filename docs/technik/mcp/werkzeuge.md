---
description: "Alle MCP-Werkzeuge von atrion mit Bereich, Art und Recht, erzeugt aus der OpenAPI-Beschreibung."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/technik/api/openapi.json, bitte nicht von Hand ändern. -->

# MCP-Werkzeuge

atrion bietet 54 Werkzeuge. Jedes entspricht einer Operation der REST-API mit denselben Eingabefeldern; die Felder stehen in der [API-Referenz](../api/referenz/index.md). Ein Werkzeug sieht nur, wer das Recht dafür hat. Mit einem Schlüssel «nur lesen» erscheinen nur die lesenden Werkzeuge.

| Werkzeug | Bereich | Art | Recht | Was es tut |
|---|---|---|---|---|
| `mandate_activate` | Mandate | schreibend | atrion Administrator | Activates a mandate in draft after checking its basic data (name, address, start). ([REST](../api/referenz/referenz-mandate.md#mandate_activate)) |
| `mandate_archive` | Mandate | schreibend | atrion Administrator | Archives a mandate. ([REST](../api/referenz/referenz-mandate.md#mandate_archive)) |
| `mandate_create` | Mandate | schreibend | atrion User | Creates a mandate. ([REST](../api/referenz/referenz-mandate.md#mandate_create)) |
| `mandate_reactivate` | Mandate | schreibend | atrion Administrator | Takes back a termination, or brings an archived mandate back to active. ([REST](../api/referenz/referenz-mandate.md#mandate_reactivate)) |
| `mandate_read` | Mandate | lesend | atrion User | Reads one mandate by its id with all fields the API shows. ([REST](../api/referenz/referenz-mandate.md#mandate_read)) |
| `mandate_search` | Mandate | lesend | atrion User | Searches mandates by filter, free text and sort. ([REST](../api/referenz/referenz-mandate.md#mandate_search)) |
| `mandate_terminate` | Mandate | schreibend | atrion Administrator | Terminates an active mandate: it stays active until date_end. ([REST](../api/referenz/referenz-mandate.md#mandate_terminate)) |
| `mandate_update` | Mandate | schreibend | atrion User | Changes fields of a mandate. ([REST](../api/referenz/referenz-mandate.md#mandate_update)) |
| `party_archive` | Parteien und Mitgliedschaften | schreibend | atrion Administrator | Archives a party. ([REST](../api/referenz/referenz-parteien.md#party_archive)) |
| `party_create` | Parteien und Mitgliedschaften | schreibend | atrion User | Creates a party. ([REST](../api/referenz/referenz-parteien.md#party_create)) |
| `party_find_duplicates` | Parteien und Mitgliedschaften | lesend | atrion User | Finds possible duplicates before creating: contacts by normalised name with postcode, date of birth or UID, and communities with the same members. ([REST](../api/referenz/referenz-parteien.md#party_find_duplicates)) |
| `party_move` | Parteien und Mitgliedschaften | schreibend | atrion User | Moves a party to a new address from a date on. ([REST](../api/referenz/referenz-parteien.md#party_move)) |
| `party_read` | Parteien und Mitgliedschaften | lesend | atrion User | Reads one party by its id with all fields the API shows. ([REST](../api/referenz/referenz-parteien.md#party_read)) |
| `party_search` | Parteien und Mitgliedschaften | lesend | atrion User | Searches parties by filter, free text and sort. ([REST](../api/referenz/referenz-parteien.md#party_search)) |
| `party_update` | Parteien und Mitgliedschaften | schreibend | atrion User | Changes fields of a party. ([REST](../api/referenz/referenz-parteien.md#party_update)) |
| `membership_correct` | Parteien und Mitgliedschaften | schreibend | atrion Administrator | Corrects dates, share or role of a membership afterwards, with a required note. ([REST](../api/referenz/referenz-parteien.md#membership_correct)) |
| `membership_create` | Parteien und Mitgliedschaften | schreibend | atrion User | Creates a membership. ([REST](../api/referenz/referenz-parteien.md#membership_create)) |
| `membership_end` | Parteien und Mitgliedschaften | schreibend | atrion User | Ends a membership on a date with a reason. ([REST](../api/referenz/referenz-parteien.md#membership_end)) |
| `membership_read` | Parteien und Mitgliedschaften | lesend | atrion User | Reads one membership by its id with all fields the API shows. ([REST](../api/referenz/referenz-parteien.md#membership_read)) |
| `membership_search` | Parteien und Mitgliedschaften | lesend | atrion User | Searches memberships by filter, free text and sort. ([REST](../api/referenz/referenz-parteien.md#membership_search)) |
| `contact_archive` | Kontakte und Adressen | schreibend | atrion Administrator | Archives a contact. ([REST](../api/referenz/referenz-kontakte.md#contact_archive)) |
| `contact_create` | Kontakte und Adressen | schreibend | atrion User | Creates a contact. ([REST](../api/referenz/referenz-kontakte.md#contact_create)) |
| `contact_move` | Kontakte und Adressen | schreibend | atrion User | Moves a contact to a new main address from a date on. ([REST](../api/referenz/referenz-kontakte.md#contact_move)) |
| `contact_read` | Kontakte und Adressen | lesend | atrion User | Reads one contact by its id with all fields the API shows. ([REST](../api/referenz/referenz-kontakte.md#contact_read)) |
| `contact_search` | Kontakte und Adressen | lesend | atrion User | Searches contacts by filter, free text and sort. ([REST](../api/referenz/referenz-kontakte.md#contact_search)) |
| `contact_update` | Kontakte und Adressen | schreibend | atrion User | Changes fields of a contact. ([REST](../api/referenz/referenz-kontakte.md#contact_update)) |
| `address_archive` | Kontakte und Adressen | schreibend | atrion User | Archives a address. ([REST](../api/referenz/referenz-kontakte.md#address_archive)) |
| `address_create` | Kontakte und Adressen | schreibend | atrion User | Creates a address. ([REST](../api/referenz/referenz-kontakte.md#address_create)) |
| `address_read` | Kontakte und Adressen | lesend | atrion User | Reads one address by its id with all fields the API shows. ([REST](../api/referenz/referenz-kontakte.md#address_read)) |
| `address_search` | Kontakte und Adressen | lesend | atrion User | Searches addresses by filter, free text and sort. ([REST](../api/referenz/referenz-kontakte.md#address_search)) |
| `address_update` | Kontakte und Adressen | schreibend | atrion User | Changes fields of a address. ([REST](../api/referenz/referenz-kontakte.md#address_update)) |
| `import_run_finish` | Import | schreibend | atrion User | Finishes a running import run and stores its report: counts per kind of data, no personal data. ([REST](../api/referenz/referenz-import.md#import_run_finish)) |
| `import_run_read` | Import | lesend | atrion User | Reads one import run by its id with all fields the API shows. ([REST](../api/referenz/referenz-import.md#import_run_read)) |
| `import_run_revert` | Import | schreibend | atrion Administrator | Deletes the records one import run created (memberships, mandates with their company, parties, settings, communications, bank accounts, addresses, contacts), in reverse load order. ([REST](../api/referenz/referenz-import.md#import_run_revert)) |
| `import_run_search` | Import | lesend | atrion User | Searches import runs by filter, free text and sort. ([REST](../api/referenz/referenz-import.md#import_run_search)) |
| `import_run_start` | Import | schreibend | atrion User | Starts a run of the atrion importer and returns its id. ([REST](../api/referenz/referenz-import.md#import_run_start)) |
| `data_go_live` | Import | schreibend | atrion Administrator | Ends the takeover of the legacy data: once and irreversibly. ([REST](../api/referenz/referenz-import.md#data_go_live)) |
| `data_reset` | Import | schreibend | atrion Administrator | Deletes all business data of atrion before go-live: memberships, mandates with their company, parties, contacts with addresses, communications and bank accounts, and the management units, regions and industries the import brought. ([REST](../api/referenz/referenz-import.md#data_reset)) |
| `data_status` | Import | lesend | atrion User | Tells whether atrion is live (data.go_live done), and since when; before it data can be reset. ([REST](../api/referenz/referenz-import.md#data_status)) |
| `master_industry_archive` | Stammdaten | schreibend | atrion Administrator | Archives a industry or occupation. ([REST](../api/referenz/referenz-stammdaten.md#master_industry_archive)) |
| `master_industry_create` | Stammdaten | schreibend | atrion Administrator | Creates a industry or occupation. ([REST](../api/referenz/referenz-stammdaten.md#master_industry_create)) |
| `master_industry_read` | Stammdaten | lesend | atrion User | Reads one industry or occupation by its id with all fields the API shows. ([REST](../api/referenz/referenz-stammdaten.md#master_industry_read)) |
| `master_industry_search` | Stammdaten | lesend | atrion User | Searches master industries by filter, free text and sort. ([REST](../api/referenz/referenz-stammdaten.md#master_industry_search)) |
| `master_industry_update` | Stammdaten | schreibend | atrion Administrator | Changes fields of a industry or occupation. ([REST](../api/referenz/referenz-stammdaten.md#master_industry_update)) |
| `master_management_unit_archive` | Stammdaten | schreibend | atrion Administrator | Archives a management unit. ([REST](../api/referenz/referenz-stammdaten.md#master_management_unit_archive)) |
| `master_management_unit_create` | Stammdaten | schreibend | atrion Administrator | Creates a management unit. ([REST](../api/referenz/referenz-stammdaten.md#master_management_unit_create)) |
| `master_management_unit_read` | Stammdaten | lesend | atrion User | Reads one management unit by its id with all fields the API shows. ([REST](../api/referenz/referenz-stammdaten.md#master_management_unit_read)) |
| `master_management_unit_search` | Stammdaten | lesend | atrion User | Searches master management units by filter, free text and sort. ([REST](../api/referenz/referenz-stammdaten.md#master_management_unit_search)) |
| `master_management_unit_update` | Stammdaten | schreibend | atrion Administrator | Changes fields of a management unit. ([REST](../api/referenz/referenz-stammdaten.md#master_management_unit_update)) |
| `master_region_archive` | Stammdaten | schreibend | atrion Administrator | Archives a region. ([REST](../api/referenz/referenz-stammdaten.md#master_region_archive)) |
| `master_region_create` | Stammdaten | schreibend | atrion Administrator | Creates a region. ([REST](../api/referenz/referenz-stammdaten.md#master_region_create)) |
| `master_region_read` | Stammdaten | lesend | atrion User | Reads one region by its id with all fields the API shows. ([REST](../api/referenz/referenz-stammdaten.md#master_region_read)) |
| `master_region_search` | Stammdaten | lesend | atrion User | Searches master regions by filter, free text and sort. ([REST](../api/referenz/referenz-stammdaten.md#master_region_search)) |
| `master_region_update` | Stammdaten | schreibend | atrion Administrator | Changes fields of a region. ([REST](../api/referenz/referenz-stammdaten.md#master_region_update)) |
