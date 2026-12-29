---
description: "atrion MCP tools for Data quality: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Data quality

Run data checks and read, take or dismiss their findings. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `quality_check_read` | reading | atrion Administrator | Reads one data check by its id with all fields the API shows. ([REST](../../api/referenz/datenqualitaet/quality_check_read.md)) |
| `quality_check_run` | writing | atrion Administrator | Runs a data check, also one that is switched off. ([REST](../../api/referenz/datenqualitaet/quality_check_run.md)) |
| `quality_check_search` | reading | atrion Administrator | Searches quality checks by filter, free text and sort. ([REST](../../api/referenz/datenqualitaet/quality_check_search.md)) |
| `quality_check_update` | writing | atrion Administrator | Changes fields of a data check. ([REST](../../api/referenz/datenqualitaet/quality_check_update.md)) |
| `quality_finding_apply` | writing | atrion User | Takes the proposal of a finding whose next_step is apply, through the operation a user would run (e.g. contact.update), and closes the finding. ([REST](../../api/referenz/datenqualitaet/quality_finding_apply.md)) |
| `quality_finding_ignore` | writing | atrion User | Dismisses an active finding: it stays out of the open list as long as a run finds it with the same facts. ([REST](../../api/referenz/datenqualitaet/quality_finding_ignore.md)) |
| `quality_finding_read` | reading | atrion User | Reads one finding of a data check by its id with all fields the API shows. ([REST](../../api/referenz/datenqualitaet/quality_finding_read.md)) |
| `quality_finding_reopen` | writing | atrion User | Makes a dismissed finding active again. ([REST](../../api/referenz/datenqualitaet/quality_finding_reopen.md)) |
| `quality_finding_search` | reading | atrion User | Searches quality findings by filter, free text and sort. ([REST](../../api/referenz/datenqualitaet/quality_finding_search.md)) |
