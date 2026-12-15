---
description: "MCP-Werkzeuge von atrion für Parteien und Mitgliedschaften: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Parteien und Mitgliedschaften

Parteien (Person, Firma, Gemeinschaft) und ihre Mitglieder mit Rolle und Anteil. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `party_archive` | schreibend | atrion Administrator | Archiviert eine Partei. ([REST](../../api/referenz/parteien/party_archive.md)) |
| `party_create` | schreibend | atrion User | Legt eine Partei an. ([REST](../../api/referenz/parteien/party_create.md)) |
| `party_find_duplicates` | lesend | atrion User | Findet vor dem Anlegen mögliche Duplikate: Kontakte über den normalisierten Namen mit PLZ, Geburtsdatum oder UID, und Gemeinschaften mit denselben Mitgliedern. ([REST](../../api/referenz/parteien/party_find_duplicates.md)) |
| `party_move` | schreibend | atrion User | Zügelt eine Partei ab einem Datum an eine neue Adresse. ([REST](../../api/referenz/parteien/party_move.md)) |
| `party_read` | lesend | atrion User | Liest eine Partei über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/parteien/party_read.md)) |
| `party_search` | lesend | atrion User | Sucht Parteien nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/parteien/party_search.md)) |
| `party_update` | schreibend | atrion User | Ändert Felder der Partei. ([REST](../../api/referenz/parteien/party_update.md)) |
| `membership_correct` | schreibend | atrion Administrator | Korrigiert Daten, Anteil oder Rolle einer Mitgliedschaft nachträglich, mit einem Pflichtvermerk. ([REST](../../api/referenz/parteien/membership_correct.md)) |
| `membership_create` | schreibend | atrion User | Legt eine Mitgliedschaft an. ([REST](../../api/referenz/parteien/membership_create.md)) |
| `membership_end` | schreibend | atrion User | Beendet eine Mitgliedschaft auf ein Datum mit einem Grund, auf Wunsch mit einer Nachfolge. ([REST](../../api/referenz/parteien/membership_end.md)) |
| `membership_read` | lesend | atrion User | Liest eine Mitgliedschaft über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/parteien/membership_read.md)) |
| `membership_search` | lesend | atrion User | Sucht Mitgliedschaften nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/parteien/membership_search.md)) |
