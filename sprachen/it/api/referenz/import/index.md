---
description: "Riferimento dell'API di atrion: Importazione. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Importazione

Importazioni per la migrazione da un sistema precedente e chiamate cumulative.

<div class="atrion-karten" markdown>
[**import_run_search** `GET /import_runs` Searches import runs by filter, free text and sort.](import_run_search.md)
[**import_run_read** `GET /import_runs/{id}` Reads one import run by its id with all fields the API shows.](import_run_read.md)
[**import_run_finish** `POST /import_runs/{id}/finish` Finishes a running import run and stores its report: counts per kind of data, no personal data.](import_run_finish.md)
[**import_run_revert** `POST /import_runs/{id}/revert` Deletes the records one import run created (memberships, mandates with their company, parties, settings, communications, bank accounts, addresses, contacts), in reverse load order.](import_run_revert.md)
[**import_run_start** `POST /op/import_run.start` Starts a run of the atrion importer and returns its id.](import_run_start.md)
[**batch** `POST /batch` Run up to 500 operations](batch.md)
[**data_go_live** `POST /op/data.go_live` Ends the takeover of the legacy data: once and irreversibly.](data_go_live.md)
[**data_reset** `POST /op/data.reset` Deletes all business data of atrion before go-live: memberships, mandates with their company, parties, contacts with addresses, communications and bank accounts, and the management units and industries the import brought.](data_reset.md)
[**data_status** `POST /op/data.status` Tells whether atrion is live (data.go_live done), and since when; before it data can be reset.](data_status.md)
</div>
