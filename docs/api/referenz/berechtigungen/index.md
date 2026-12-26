---
description: "atrion API-Referenz: Verwaltungen, Teams und Benutzer. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Verwaltungen, Teams und Benutzer

Verwaltungen, Teams und welche Personen für welche Verwaltung arbeiten (Administration › Zugriff).

<div class="atrion-karten" markdown>
[**management_unit_search** `GET /management_units` Sucht Verwaltungen nach Filter, Freitext und Sortierung.](management_unit_search.md)
[**management_unit_create** `POST /management_units` Legt eine Verwaltung an.](management_unit_create.md)
[**management_unit_read** `GET /management_units/{id}` Liest eine Verwaltung über die Id, mit allen Feldern, die die API zeigt.](management_unit_read.md)
[**management_unit_update** `PATCH /management_units/{id}` Ändert Felder der Verwaltung.](management_unit_update.md)
[**management_unit_archive** `POST /management_units/{id}/archive` Archiviert eine Verwaltung.](management_unit_archive.md)
[**team_search** `GET /teams` Sucht Teams nach Filter, Freitext und Sortierung.](team_search.md)
[**team_create** `POST /teams` Legt ein Team an.](team_create.md)
[**team_read** `GET /teams/{id}` Liest ein Team über die Id, mit allen Feldern, die die API zeigt.](team_read.md)
[**team_update** `PATCH /teams/{id}` Ändert Felder des Teams.](team_update.md)
[**team_archive** `POST /teams/{id}/archive` Archiviert ein Team.](team_archive.md)
[**atrion_user_search** `GET /atrion_users` Sucht atrion Benutzer nach Filter, Freitext und Sortierung.](atrion_user_search.md)
[**atrion_user_read** `GET /atrion_users/{id}` Liest einen Benutzer über die Id, mit allen Feldern, die die API zeigt.](atrion_user_read.md)
[**atrion_user_update** `PATCH /atrion_users/{id}` Ändert Felder des Benutzers.](atrion_user_update.md)
</div>
