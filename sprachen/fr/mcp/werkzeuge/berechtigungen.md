---
description: "Outils MCP d'atrion pour Gérances, équipes et utilisateurs : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Gérances, équipes et utilisateurs

Gérances, équipes et quelles personnes travaillent pour quelle gérance (app Autorisations). Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `management_unit_archive` | écriture | atrion Administrator | Archives a management unit. ([REST](../../api/referenz/berechtigungen/management_unit_archive.md)) |
| `management_unit_create` | écriture | atrion Administrator | Creates a management unit. ([REST](../../api/referenz/berechtigungen/management_unit_create.md)) |
| `management_unit_read` | lecture | atrion User | Reads one management unit by its id with all fields the API shows. ([REST](../../api/referenz/berechtigungen/management_unit_read.md)) |
| `management_unit_search` | lecture | atrion User | Searches management units by filter, free text and sort. ([REST](../../api/referenz/berechtigungen/management_unit_search.md)) |
| `management_unit_update` | écriture | atrion Administrator | Changes fields of a management unit. ([REST](../../api/referenz/berechtigungen/management_unit_update.md)) |
| `team_archive` | écriture | atrion Administrator | Archives a team. ([REST](../../api/referenz/berechtigungen/team_archive.md)) |
| `team_create` | écriture | atrion Administrator | Creates a team. ([REST](../../api/referenz/berechtigungen/team_create.md)) |
| `team_read` | lecture | atrion User | Reads one team by its id with all fields the API shows. ([REST](../../api/referenz/berechtigungen/team_read.md)) |
| `team_search` | lecture | atrion User | Searches teams by filter, free text and sort. ([REST](../../api/referenz/berechtigungen/team_search.md)) |
| `team_update` | écriture | atrion Administrator | Changes fields of a team. ([REST](../../api/referenz/berechtigungen/team_update.md)) |
| `atrion_user_read` | lecture | atrion Administrator | Reads one user by its id with all fields the API shows. ([REST](../../api/referenz/berechtigungen/atrion_user_read.md)) |
| `atrion_user_search` | lecture | atrion Administrator | Searches atrion users by filter, free text and sort. ([REST](../../api/referenz/berechtigungen/atrion_user_search.md)) |
| `atrion_user_update` | écriture | atrion Administrator | Changes fields of a user. ([REST](../../api/referenz/berechtigungen/atrion_user_update.md)) |
