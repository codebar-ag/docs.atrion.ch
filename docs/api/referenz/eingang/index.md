---
description: "atrion API-Referenz: Eingang. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Eingang

Dokumente in den Eingang legen, prüfen, ablegen und zurücknehmen, dazu die Regeln je Dokumentart.

<div class="atrion-karten" markdown>
[**inbox_entry_search** `GET /inbox_entries` Sucht Einträge des Eingangs nach Filter, Freitext und Sortierung.](inbox_entry_search.md)
[**inbox_entry_create** `POST /inbox_entries` Legt einen Eintrag des Eingangs an.](inbox_entry_create.md)
[**inbox_entry_read** `GET /inbox_entries/{id}` Liest einen Eintrag des Eingangs über die Id, mit allen Feldern, die die API zeigt.](inbox_entry_read.md)
[**inbox_entry_update** `PATCH /inbox_entries/{id}` Ändert Felder des Eintrags des Eingangs.](inbox_entry_update.md)
[**inbox_entry_archive** `POST /inbox_entries/{id}/archive` Archiviert einen Eintrag des Eingangs.](inbox_entry_archive.md)
[**inbox_entry_file** `POST /inbox_entries/{id}/file` Legt ein Dokument des Eingangs bei seinen Datensätzen ab, mit einer Referenz.](inbox_entry_file.md)
[**inbox_entry_retry** `POST /inbox_entries/{id}/retry` Liest und erkennt ein Dokument des Eingangs im Hintergrund noch einmal, gründlicher als beim ersten Mal: nach einem Fehler oder wenn Text oder Daten falsch sind.](inbox_entry_retry.md)
[**inbox_entry_take_back** `POST /inbox_entries/{id}/take_back` Nimmt ein abgelegtes Dokument in den Eingang zurück, zum Beispiel wenn es beim falschen Mandat abgelegt wurde: Kein Datensatz zeigt es mehr, seine Referenz bleibt.](inbox_entry_take_back.md)
[**inbox_entry_text** `POST /inbox_entries/{id}/text` Liest den Text eines Dokuments des Eingangs in Teilen von 8000 Zeichen, dazu das E-Mail, mit dem es kam.](inbox_entry_text.md)
[**inbox_rule_search** `GET /inbox_rules` Sucht Regeln des Eingangs nach Filter, Freitext und Sortierung.](inbox_rule_search.md)
[**inbox_rule_read** `GET /inbox_rules/{id}` Liest eine Regel des Eingangs über die Id, mit allen Feldern, die die API zeigt.](inbox_rule_read.md)
[**inbox_rule_update** `PATCH /inbox_rules/{id}` Ändert Felder der Regel des Eingangs.](inbox_rule_update.md)
</div>
