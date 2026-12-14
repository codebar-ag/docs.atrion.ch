---
description: "atrion MCP tools for Master data: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Master data

The selection lists. Locked lists are only available for reading through REST. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `master_data_lists` | reading | atrion User | Returns every master data list of atrion at once: per list its values with id, code, labels in German, French, Italian and English, position and active flag. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `master_industry_archive` | writing | atrion Administrator | Archives a industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | writing | atrion Administrator | Creates a industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | reading | atrion User | Reads one industry or occupation by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | reading | atrion User | Searches master industries by filter, free text and sort. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | writing | atrion Administrator | Changes fields of a industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
