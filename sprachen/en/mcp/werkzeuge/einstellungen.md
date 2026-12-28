---
description: "atrion MCP tools for Settings: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Settings

Read, change and reset the settings of atrion, also for a single mandate. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `setting_read` | reading | atrion Administrator | Reads one setting by its id with all fields the API shows. ([REST](../../api/referenz/einstellungen/setting_read.md)) |
| `setting_reset` | writing | atrion Administrator | Resets a setting to its default, or with mandate removes the own value of that mandate. ([REST](../../api/referenz/einstellungen/setting_reset.md)) |
| `setting_search` | reading | atrion Administrator | Searches settings by filter, free text and sort. ([REST](../../api/referenz/einstellungen/setting_search.md)) |
| `setting_update` | writing | atrion Administrator | Changes fields of a setting. ([REST](../../api/referenz/einstellungen/setting_update.md)) |
