---
description: "atrion MCP tools for Management units, teams and users: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Management units, teams and users

Management units, teams and which people work for which management unit (Administration › Access). The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `management_unit_archive` | writing | atrion Administrator | Archives a management unit. ([REST](../../api/referenz/berechtigungen/management_unit_archive.md)) |
| `management_unit_create` | writing | atrion Administrator | Creates a management unit. ([REST](../../api/referenz/berechtigungen/management_unit_create.md)) |
| `management_unit_read` | reading | atrion User | Reads one management unit by its id with all fields the API shows. ([REST](../../api/referenz/berechtigungen/management_unit_read.md)) |
| `management_unit_search` | reading | atrion User | Searches management units by filter, free text and sort. ([REST](../../api/referenz/berechtigungen/management_unit_search.md)) |
| `management_unit_update` | writing | atrion Administrator | Changes fields of a management unit. ([REST](../../api/referenz/berechtigungen/management_unit_update.md)) |
| `team_archive` | writing | atrion Administrator | Archives a team. ([REST](../../api/referenz/berechtigungen/team_archive.md)) |
| `team_create` | writing | atrion Administrator | Creates a team. ([REST](../../api/referenz/berechtigungen/team_create.md)) |
| `team_read` | reading | atrion User | Reads one team by its id with all fields the API shows. ([REST](../../api/referenz/berechtigungen/team_read.md)) |
| `team_search` | reading | atrion User | Searches teams by filter, free text and sort. ([REST](../../api/referenz/berechtigungen/team_search.md)) |
| `team_update` | writing | atrion Administrator | Changes fields of a team. ([REST](../../api/referenz/berechtigungen/team_update.md)) |
| `atrion_user_read` | reading | atrion Administrator | Reads one user by its id with all fields the API shows. ([REST](../../api/referenz/berechtigungen/atrion_user_read.md)) |
| `atrion_user_search` | reading | atrion Administrator | Searches atrion users by filter, free text and sort. ([REST](../../api/referenz/berechtigungen/atrion_user_search.md)) |
| `atrion_user_update` | writing | atrion Administrator | Changes fields of a user. ([REST](../../api/referenz/berechtigungen/atrion_user_update.md)) |
