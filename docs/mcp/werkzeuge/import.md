---
description: "MCP-Werkzeuge von atrion für Import: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

Importläufe für die Übernahme aus einem Vorsystem und Sammelaufrufe. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `import_run_finish` | schreibend | atrion User | Schliesst einen laufenden Importlauf ab und speichert seinen Bericht: Zahlen je Art von Daten, keine Personendaten. ([REST](../../api/referenz/import/import_run_finish.md)) |
| `import_run_read` | lesend | atrion User | Liest einen Importlauf über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/import/import_run_read.md)) |
| `import_run_revert` | schreibend | atrion Administrator | Löscht die Datensätze, die ein Importlauf angelegt hat (Mitgliedschaften, Mandate mit ihrer Firma, Parteien, Einstellungen, Kommunikationen, Bankkonten, Adressen, Kontakte), in umgekehrter Ladereihenfolge. ([REST](../../api/referenz/import/import_run_revert.md)) |
| `import_run_search` | lesend | atrion User | Sucht Importläufe nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/import/import_run_search.md)) |
| `import_run_start` | schreibend | atrion User | Startet einen Lauf des atrion Importers und gibt seine Id zurück. ([REST](../../api/referenz/import/import_run_start.md)) |
| `data_go_live` | schreibend | atrion Administrator | Schliesst die Übernahme der Altdaten ab: einmal und unumkehrbar. ([REST](../../api/referenz/import/data_go_live.md)) |
| `data_reset` | schreibend | atrion Administrator | Löscht vor dem Go-live alle Geschäftsdaten von atrion: Mitgliedschaften, Mandate mit ihrer Firma, Parteien, Kontakte mit Adressen, Kommunikationen und Bankkonten sowie die Verwaltungen und Branchen, die der Import gebracht hat. ([REST](../../api/referenz/import/data_reset.md)) |
| `data_status` | lesend | atrion User | Sagt, ob atrion live ist (data.go_live erfolgt) und seit wann; vorher lassen sich die Daten zurücksetzen. ([REST](../../api/referenz/import/data_status.md)) |
