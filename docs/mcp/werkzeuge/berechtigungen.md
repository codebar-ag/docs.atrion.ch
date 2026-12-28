---
description: "MCP-Werkzeuge von atrion für Verwaltungen, Teams und Benutzer: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Verwaltungen, Teams und Benutzer

Verwaltungen, Teams und welche Personen für welche Verwaltung arbeiten (App Berechtigungen). Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `management_unit_archive` | schreibend | atrion Administrator | Archiviert eine Verwaltung. ([REST](../../api/referenz/berechtigungen/management_unit_archive.md)) |
| `management_unit_create` | schreibend | atrion Administrator | Legt eine Verwaltung an. ([REST](../../api/referenz/berechtigungen/management_unit_create.md)) |
| `management_unit_read` | lesend | atrion User | Liest eine Verwaltung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/berechtigungen/management_unit_read.md)) |
| `management_unit_search` | lesend | atrion User | Sucht Verwaltungen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/berechtigungen/management_unit_search.md)) |
| `management_unit_update` | schreibend | atrion Administrator | Ändert Felder der Verwaltung. ([REST](../../api/referenz/berechtigungen/management_unit_update.md)) |
| `team_archive` | schreibend | atrion Administrator | Archiviert ein Team. ([REST](../../api/referenz/berechtigungen/team_archive.md)) |
| `team_attach` | schreibend | atrion User | Ordnet ein Team einem Mandat oder einer Verwaltung zu: Seine Mitglieder sehen das Mandat oder jedes Mandat der Verwaltung. ([REST](../../api/referenz/berechtigungen/team_attach.md)) |
| `team_create` | schreibend | atrion Administrator | Legt ein Team an. ([REST](../../api/referenz/berechtigungen/team_create.md)) |
| `team_detach` | schreibend | atrion User | Löst ein Team von einem Mandat oder einer Verwaltung: Seine Mitglieder sehen es nicht mehr, ausser ein anderes Team oder eine andere Zuordnung erlaubt es. ([REST](../../api/referenz/berechtigungen/team_detach.md)) |
| `team_read` | lesend | atrion User | Liest ein Team über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/berechtigungen/team_read.md)) |
| `team_restore` | schreibend | atrion Administrator | Stellt ein archiviertes Team wieder her: Seine Mitglieder sehen die zugeordneten Mandate wieder. ([REST](../../api/referenz/berechtigungen/team_restore.md)) |
| `team_search` | lesend | atrion User | Sucht Teams nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/berechtigungen/team_search.md)) |
| `team_update` | schreibend | atrion Administrator | Ändert Felder des Teams. ([REST](../../api/referenz/berechtigungen/team_update.md)) |
| `team_member_create` | schreibend | atrion Administrator | Nimmt eine Person in ein Team auf. ([REST](../../api/referenz/berechtigungen/team_member_create.md)) |
| `team_member_read` | lesend | atrion User | Liest ein Teammitglied über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/berechtigungen/team_member_read.md)) |
| `team_member_remove` | schreibend | atrion Administrator | Nimmt eine Person aus einem Team: Der Zugriff auf die Mandate des Teams endet sofort, ausser ein anderes Team erlaubt ihn. ([REST](../../api/referenz/berechtigungen/team_member_remove.md)) |
| `team_member_search` | lesend | atrion User | Sucht Teammitglieder nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/berechtigungen/team_member_search.md)) |
| `team_member_update` | schreibend | atrion Administrator | Ändert Felder eines Teammitglieds. ([REST](../../api/referenz/berechtigungen/team_member_update.md)) |
| `atrion_user_read` | lesend | atrion Administrator | Liest einen Benutzer über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/berechtigungen/atrion_user_read.md)) |
| `atrion_user_search` | lesend | atrion Administrator | Sucht atrion Benutzer nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/berechtigungen/atrion_user_search.md)) |
