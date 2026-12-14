---
description: "Strumenti MCP di atrion per Amministrazioni, team e utenti: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Amministrazioni, team e utenti

Amministrazioni, team e quali persone lavorano per quale amministrazione (app Autorizzazioni). I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `management_unit_archive` | scrittura | atrion Administrator | Archives a management unit. ([REST](../../api/referenz/berechtigungen/management_unit_archive.md)) |
| `management_unit_create` | scrittura | atrion Administrator | Creates a management unit. ([REST](../../api/referenz/berechtigungen/management_unit_create.md)) |
| `management_unit_read` | lettura | atrion User | Reads one management unit by its id with all fields the API shows. ([REST](../../api/referenz/berechtigungen/management_unit_read.md)) |
| `management_unit_search` | lettura | atrion User | Searches management units by filter, free text and sort. ([REST](../../api/referenz/berechtigungen/management_unit_search.md)) |
| `management_unit_update` | scrittura | atrion Administrator | Changes fields of a management unit. ([REST](../../api/referenz/berechtigungen/management_unit_update.md)) |
| `team_archive` | scrittura | atrion Administrator | Archives a team. ([REST](../../api/referenz/berechtigungen/team_archive.md)) |
| `team_create` | scrittura | atrion Administrator | Creates a team. ([REST](../../api/referenz/berechtigungen/team_create.md)) |
| `team_read` | lettura | atrion User | Reads one team by its id with all fields the API shows. ([REST](../../api/referenz/berechtigungen/team_read.md)) |
| `team_search` | lettura | atrion User | Searches teams by filter, free text and sort. ([REST](../../api/referenz/berechtigungen/team_search.md)) |
| `team_update` | scrittura | atrion Administrator | Changes fields of a team. ([REST](../../api/referenz/berechtigungen/team_update.md)) |
| `atrion_user_read` | lettura | atrion Administrator | Reads one user by its id with all fields the API shows. ([REST](../../api/referenz/berechtigungen/atrion_user_read.md)) |
| `atrion_user_search` | lettura | atrion Administrator | Searches atrion users by filter, free text and sort. ([REST](../../api/referenz/berechtigungen/atrion_user_search.md)) |
| `atrion_user_update` | scrittura | atrion Administrator | Changes fields of a user. ([REST](../../api/referenz/berechtigungen/atrion_user_update.md)) |
