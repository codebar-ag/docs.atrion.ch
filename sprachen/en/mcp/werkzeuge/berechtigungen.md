---
description: "atrion MCP tools for Management units, teams and users: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Management units, teams and users

Management units, teams and which people work for which management unit (Permissions app). The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `management_unit_archive` | writing | atrion Administrator | Archives a management unit. ([REST](../../api/referenz/berechtigungen/management_unit_archive.md)) |
| `management_unit_create` | writing | atrion Administrator | Creates a management unit. ([REST](../../api/referenz/berechtigungen/management_unit_create.md)) |
| `management_unit_read` | reading | atrion User | Reads one management unit by its id with all fields the API shows. ([REST](../../api/referenz/berechtigungen/management_unit_read.md)) |
| `management_unit_search` | reading | atrion User | Searches management units by filter, free text and sort. ([REST](../../api/referenz/berechtigungen/management_unit_search.md)) |
| `management_unit_update` | writing | atrion Administrator | Changes fields of a management unit. ([REST](../../api/referenz/berechtigungen/management_unit_update.md)) |
| `team_archive` | writing | atrion Administrator | Archives a team. ([REST](../../api/referenz/berechtigungen/team_archive.md)) |
| `team_attach` | writing | atrion User | Attaches a team to a mandate or to a management unit: its members see the mandate, or every mandate of the unit. ([REST](../../api/referenz/berechtigungen/team_attach.md)) |
| `team_create` | writing | atrion Administrator | Creates a team. ([REST](../../api/referenz/berechtigungen/team_create.md)) |
| `team_detach` | writing | atrion User | Detaches a team from a mandate or a management unit: its members no longer see it, unless another team or attachment gives it. ([REST](../../api/referenz/berechtigungen/team_detach.md)) |
| `team_read` | reading | atrion User | Reads one team by its id with all fields the API shows. ([REST](../../api/referenz/berechtigungen/team_read.md)) |
| `team_restore` | writing | atrion Administrator | Brings an archived team back: its members see the mandates it is attached to again. ([REST](../../api/referenz/berechtigungen/team_restore.md)) |
| `team_search` | reading | atrion User | Searches teams by filter, free text and sort. ([REST](../../api/referenz/berechtigungen/team_search.md)) |
| `team_update` | writing | atrion Administrator | Changes fields of a team. ([REST](../../api/referenz/berechtigungen/team_update.md)) |
| `team_member_create` | writing | atrion Administrator | Creates a team member. ([REST](../../api/referenz/berechtigungen/team_member_create.md)) |
| `team_member_read` | reading | atrion User | Reads one team member by its id with all fields the API shows. ([REST](../../api/referenz/berechtigungen/team_member_read.md)) |
| `team_member_remove` | writing | atrion Administrator | Takes a person out of a team: the access to the mandates of the team ends at once, unless another team gives it. ([REST](../../api/referenz/berechtigungen/team_member_remove.md)) |
| `team_member_search` | reading | atrion User | Searches team members by filter, free text and sort. ([REST](../../api/referenz/berechtigungen/team_member_search.md)) |
| `team_member_update` | writing | atrion Administrator | Changes fields of a team member. ([REST](../../api/referenz/berechtigungen/team_member_update.md)) |
| `atrion_user_read` | reading | atrion Administrator | Reads one user by its id with all fields the API shows. ([REST](../../api/referenz/berechtigungen/atrion_user_read.md)) |
| `atrion_user_search` | reading | atrion Administrator | Searches atrion users by filter, free text and sort. ([REST](../../api/referenz/berechtigungen/atrion_user_search.md)) |
