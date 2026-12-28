---
description: "atrion API-Referenz: Verwaltungen, Teams und Benutzer. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Verwaltungen, Teams und Benutzer

Verwaltungen, Teams und welche Personen für welche Verwaltung arbeiten (App Berechtigungen).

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
[**team_attach** `POST /teams/{id}/attach` Ordnet ein Team einem Mandat oder einer Verwaltung zu: Seine Mitglieder sehen das Mandat oder jedes Mandat der Verwaltung.](team_attach.md)
[**team_detach** `POST /teams/{id}/detach` Löst ein Team von einem Mandat oder einer Verwaltung: Seine Mitglieder sehen es nicht mehr, ausser ein anderes Team oder eine andere Zuordnung erlaubt es.](team_detach.md)
[**team_restore** `POST /teams/{id}/restore` Stellt ein archiviertes Team wieder her: Seine Mitglieder sehen die zugeordneten Mandate wieder.](team_restore.md)
[**team_member_search** `GET /team_members` Sucht Teammitglieder nach Filter, Freitext und Sortierung.](team_member_search.md)
[**team_member_create** `POST /team_members` Nimmt eine Person in ein Team auf.](team_member_create.md)
[**team_member_read** `GET /team_members/{id}` Liest ein Teammitglied über die Id, mit allen Feldern, die die API zeigt.](team_member_read.md)
[**team_member_update** `PATCH /team_members/{id}` Ändert Felder eines Teammitglieds.](team_member_update.md)
[**team_member_remove** `POST /team_members/{id}/remove` Nimmt eine Person aus einem Team: Der Zugriff auf die Mandate des Teams endet sofort, ausser ein anderes Team erlaubt ihn.](team_member_remove.md)
[**atrion_user_search** `GET /atrion_users` Sucht atrion Benutzer nach Filter, Freitext und Sortierung.](atrion_user_search.md)
[**atrion_user_read** `GET /atrion_users/{id}` Liest einen Benutzer über die Id, mit allen Feldern, die die API zeigt.](atrion_user_read.md)
</div>
