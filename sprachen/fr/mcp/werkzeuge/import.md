---
description: "Outils MCP d'atrion pour Import : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

Imports pour la reprise depuis un ancien système et appels groupés. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `import_run_finish` | écriture | atrion User | Finishes a running import run and stores its report: counts per kind of data, no personal data. ([REST](../../api/referenz/import/import_run_finish.md)) |
| `import_run_read` | lecture | atrion User | Reads one import run by its id with all fields the API shows. ([REST](../../api/referenz/import/import_run_read.md)) |
| `import_run_revert` | écriture | atrion Administrator | Deletes the records one import run created (memberships, mandates with their company, parties, settings, communications, bank accounts, addresses, contacts), in reverse load order. ([REST](../../api/referenz/import/import_run_revert.md)) |
| `import_run_search` | lecture | atrion User | Searches import runs by filter, free text and sort. ([REST](../../api/referenz/import/import_run_search.md)) |
| `import_run_start` | écriture | atrion User | Starts a run of the atrion importer and returns its id. ([REST](../../api/referenz/import/import_run_start.md)) |
| `data_go_live` | écriture | atrion Administrator | Ends the takeover of the legacy data: once and irreversibly. ([REST](../../api/referenz/import/data_go_live.md)) |
| `data_reset` | écriture | atrion Administrator | Deletes all business data of atrion before go-live: memberships, mandates with their company, parties, contacts with addresses, communications and bank accounts, and the management units and industries the import brought. ([REST](../../api/referenz/import/data_reset.md)) |
| `data_status` | lecture | atrion User | Tells whether atrion is live (data.go_live done), and since when; before it data can be reset. ([REST](../../api/referenz/import/data_status.md)) |
