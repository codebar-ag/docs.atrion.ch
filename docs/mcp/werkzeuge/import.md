---
description: "MCP-Werkzeuge von atrion für Import: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

Importläufe für die Übernahme aus einem Vorsystem und Sammelaufrufe. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `import_run_finish` | schreibend | atrion User | Finishes a running import run and stores its report: counts per kind of data, no personal data. ([REST](../../api/referenz/import/import_run_finish.md)) |
| `import_run_read` | lesend | atrion User | Reads one import run by its id with all fields the API shows. ([REST](../../api/referenz/import/import_run_read.md)) |
| `import_run_revert` | schreibend | atrion Administrator | Deletes the records one import run created (memberships, mandates with their company, parties, settings, communications, bank accounts, addresses, contacts), in reverse load order. ([REST](../../api/referenz/import/import_run_revert.md)) |
| `import_run_search` | lesend | atrion User | Searches import runs by filter, free text and sort. ([REST](../../api/referenz/import/import_run_search.md)) |
| `import_run_start` | schreibend | atrion User | Starts a run of the atrion importer and returns its id. ([REST](../../api/referenz/import/import_run_start.md)) |
| `data_go_live` | schreibend | atrion Administrator | Ends the takeover of the legacy data: once and irreversibly. ([REST](../../api/referenz/import/data_go_live.md)) |
| `data_reset` | schreibend | atrion Administrator | Deletes all business data of atrion before go-live: memberships, mandates with their company, parties, contacts with addresses, communications and bank accounts, and the management units, regions and industries the import brought. ([REST](../../api/referenz/import/data_reset.md)) |
| `data_status` | lesend | atrion User | Tells whether atrion is live (data.go_live done), and since when; before it data can be reset. ([REST](../../api/referenz/import/data_status.md)) |
