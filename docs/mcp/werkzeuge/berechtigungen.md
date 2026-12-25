---
description: "MCP-Werkzeuge von atrion für Verwaltungen, Teams und Benutzer: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Verwaltungen, Teams und Benutzer

Verwaltungen, Teams und welche Personen für welche Verwaltung arbeiten (Administration › Zugriff). Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `management_unit_archive` | schreibend | atrion Administrator | Archiviert eine Verwaltung. ([REST](../../api/referenz/berechtigungen/management_unit_archive.md)) |
| `management_unit_create` | schreibend | atrion Administrator | Legt eine Verwaltung an. ([REST](../../api/referenz/berechtigungen/management_unit_create.md)) |
| `management_unit_read` | lesend | atrion User | Liest eine Verwaltung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/berechtigungen/management_unit_read.md)) |
| `management_unit_search` | lesend | atrion User | Sucht Verwaltungen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/berechtigungen/management_unit_search.md)) |
| `management_unit_update` | schreibend | atrion Administrator | Ändert Felder der Verwaltung. ([REST](../../api/referenz/berechtigungen/management_unit_update.md)) |
| `team_archive` | schreibend | atrion Administrator | Archiviert ein Team. ([REST](../../api/referenz/berechtigungen/team_archive.md)) |
| `team_create` | schreibend | atrion Administrator | Legt ein Team an. ([REST](../../api/referenz/berechtigungen/team_create.md)) |
| `team_read` | lesend | atrion User | Liest ein Team über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/berechtigungen/team_read.md)) |
| `team_search` | lesend | atrion User | Sucht Teams nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/berechtigungen/team_search.md)) |
| `team_update` | schreibend | atrion Administrator | Ändert Felder des Teams. ([REST](../../api/referenz/berechtigungen/team_update.md)) |
| `atrion_user_read` | lesend | atrion Administrator | Liest einen Benutzer über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/berechtigungen/atrion_user_read.md)) |
| `atrion_user_search` | lesend | atrion Administrator | Sucht atrion Benutzer nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/berechtigungen/atrion_user_search.md)) |
| `atrion_user_update` | schreibend | atrion Administrator | Ändert Felder des Benutzers. ([REST](../../api/referenz/berechtigungen/atrion_user_update.md)) |
