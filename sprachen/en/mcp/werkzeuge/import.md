---
description: "atrion MCP tools for Import: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

Import runs for migrating from a previous system, and batch calls. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `import_run_finish` | writing | atrion User | Finishes a running import run and stores its report: counts per kind of data, no personal data. ([REST](../../api/referenz/import/import_run_finish.md)) |
| `import_run_read` | reading | atrion User | Reads one import run by its id with all fields the API shows. ([REST](../../api/referenz/import/import_run_read.md)) |
| `import_run_revert` | writing | atrion Administrator | Deletes the records one import run created (memberships, mandates with their company, parties, settings, communications, bank accounts, addresses, contacts), in reverse load order. ([REST](../../api/referenz/import/import_run_revert.md)) |
| `import_run_search` | reading | atrion User | Searches import runs by filter, free text and sort. ([REST](../../api/referenz/import/import_run_search.md)) |
| `import_run_start` | writing | atrion User | Starts a run of the atrion importer and returns its id. ([REST](../../api/referenz/import/import_run_start.md)) |
| `data_go_live` | writing | atrion Administrator | Ends the takeover of the legacy data: once and irreversibly. ([REST](../../api/referenz/import/data_go_live.md)) |
| `data_reset` | writing | atrion Administrator | Deletes all business data of atrion before go-live: memberships, mandates with their company, parties, contacts with addresses, communications and bank accounts, and the management units and industries the import brought. ([REST](../../api/referenz/import/data_reset.md)) |
| `data_status` | reading | atrion User | Tells whether atrion is live (data.go_live done), and since when; before it data can be reset. ([REST](../../api/referenz/import/data_status.md)) |
