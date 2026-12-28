---
description: "atrion API reference: Import. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

The import of an instance with start and end, and batch calls with up to 500 operations, for example for migrating from a previous system, also as a dry run.

<div class="atrion-karten" markdown>
[**import_run_search** `GET /import_runs` Searches import runs by filter, free text and sort.](import_run_search.md)
[**import_run_current** `POST /import_runs/current` Whether this instance was filled by an import already, and by which one.](import_run_current.md)
[**import_run_start** `POST /import_runs/start` Announces the import of this instance before its first record.](import_run_start.md)
[**import_run_read** `GET /import_runs/{id}` Reads one import by its id with all fields the API shows.](import_run_read.md)
[**import_run_finish** `POST /import_runs/{id}/finish` Closes the import after its last record, with the number of records it created.](import_run_finish.md)
[**batch** `POST /batch` Run up to 500 operations](batch.md)
</div>
