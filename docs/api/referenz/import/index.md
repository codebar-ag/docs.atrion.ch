---
description: "atrion API-Referenz: Import. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

Importläufe für die Übernahme aus einem Vorsystem und Sammelaufrufe.

<div class="atrion-karten" markdown>
[**import_run_search** `GET /import_runs` Sucht Importläufe nach Filter, Freitext und Sortierung.](import_run_search.md)
[**import_run_read** `GET /import_runs/{id}` Liest einen Importlauf über die Id, mit allen Feldern, die die API zeigt.](import_run_read.md)
[**import_run_finish** `POST /import_runs/{id}/finish` Schliesst einen laufenden Importlauf ab und speichert seinen Bericht: Zahlen je Art von Daten, keine Personendaten.](import_run_finish.md)
[**import_run_revert** `POST /import_runs/{id}/revert` Löscht die Datensätze, die ein Importlauf angelegt hat (Mitgliedschaften, Mandate mit ihrer Firma, Parteien, Einstellungen, Kommunikationen, Bankkonten, Adressen, Kontakte), in umgekehrter Ladereihenfolge.](import_run_revert.md)
[**import_run_start** `POST /op/import_run.start` Startet einen Lauf des atrion Importers und gibt seine Id zurück.](import_run_start.md)
[**batch** `POST /batch` Bis zu 500 Operationen ausführen](batch.md)
[**data_go_live** `POST /op/data.go_live` Schliesst die Übernahme der Altdaten ab: einmal und unumkehrbar.](data_go_live.md)
[**data_reset** `POST /op/data.reset` Löscht vor dem Go-live alle Geschäftsdaten von atrion: Mitgliedschaften, Mandate mit ihrer Firma, Parteien, Kontakte mit Adressen, Kommunikationen und Bankkonten sowie die Verwaltungen und Branchen, die der Import gebracht hat.](data_reset.md)
[**data_status** `POST /op/data.status` Sagt, ob atrion live ist (data.go_live erfolgt) und seit wann; vorher lassen sich die Daten zurücksetzen.](data_status.md)
</div>
