---
description: "atrion API reference: Management units, teams and users. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Management units, teams and users

Management units, teams and which people work for which management unit (Permissions app).

<div class="atrion-karten" markdown>
[**management_unit_search** `GET /management_units` Searches management units by filter, free text and sort.](management_unit_search.md)
[**management_unit_create** `POST /management_units` Creates a management unit.](management_unit_create.md)
[**management_unit_read** `GET /management_units/{id}` Reads one management unit by its id with all fields the API shows.](management_unit_read.md)
[**management_unit_update** `PATCH /management_units/{id}` Changes fields of a management unit.](management_unit_update.md)
[**management_unit_archive** `POST /management_units/{id}/archive` Archives a management unit.](management_unit_archive.md)
[**team_search** `GET /teams` Searches teams by filter, free text and sort.](team_search.md)
[**team_create** `POST /teams` Creates a team.](team_create.md)
[**team_read** `GET /teams/{id}` Reads one team by its id with all fields the API shows.](team_read.md)
[**team_update** `PATCH /teams/{id}` Changes fields of a team.](team_update.md)
[**team_archive** `POST /teams/{id}/archive` Archives a team.](team_archive.md)
[**team_attach** `POST /teams/{id}/attach` Attaches a team to a mandate or to a management unit: its members see the mandate, or every mandate of the unit.](team_attach.md)
[**team_detach** `POST /teams/{id}/detach` Detaches a team from a mandate or a management unit: its members no longer see it, unless another team or attachment gives it.](team_detach.md)
[**team_restore** `POST /teams/{id}/restore` Brings an archived team back: its members see the mandates it is attached to again.](team_restore.md)
[**team_member_search** `GET /team_members` Searches team members by filter, free text and sort.](team_member_search.md)
[**team_member_create** `POST /team_members` Creates a team member.](team_member_create.md)
[**team_member_read** `GET /team_members/{id}` Reads one team member by its id with all fields the API shows.](team_member_read.md)
[**team_member_update** `PATCH /team_members/{id}` Changes fields of a team member.](team_member_update.md)
[**team_member_remove** `POST /team_members/{id}/remove` Takes a person out of a team: the access to the mandates of the team ends at once, unless another team gives it.](team_member_remove.md)
[**atrion_user_search** `GET /atrion_users` Searches atrion users by filter, free text and sort.](atrion_user_search.md)
[**atrion_user_read** `GET /atrion_users/{id}` Reads one user by its id with all fields the API shows.](atrion_user_read.md)
</div>
