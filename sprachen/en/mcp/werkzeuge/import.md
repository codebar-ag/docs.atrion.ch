---
description: "atrion MCP tools for Import: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

The import of an instance with start and end, and batch calls with up to 500 operations, for example for migrating from a previous system, also as a dry run. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `import_run_current` | reading | atrion Administrator | Whether this instance was filled by an import already, and by which one. ([REST](../../api/referenz/import/import_run_current.md)) |
| `import_run_finish` | writing | atrion Administrator | Closes the import after its last record, with the number of records it created. ([REST](../../api/referenz/import/import_run_finish.md)) |
| `import_run_read` | reading | atrion Administrator | Reads one import by its id with all fields the API shows. ([REST](../../api/referenz/import/import_run_read.md)) |
| `import_run_search` | reading | atrion Administrator | Searches import runs by filter, free text and sort. ([REST](../../api/referenz/import/import_run_search.md)) |
| `import_run_start` | writing | atrion Administrator | Announces the import of this instance before its first record. ([REST](../../api/referenz/import/import_run_start.md)) |
