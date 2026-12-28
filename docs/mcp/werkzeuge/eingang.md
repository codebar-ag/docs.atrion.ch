---
description: "MCP-Werkzeuge von atrion für Eingang: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Eingang

Dokumente in den Eingang legen, prüfen, ablegen und zurücknehmen, dazu die Regeln je Dokumentart. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `inbox_entry_archive` | schreibend | atrion_inbox.group_inbox | Archiviert einen Eintrag des Eingangs. ([REST](../../api/referenz/eingang/inbox_entry_archive.md)) |
| `inbox_entry_create` | schreibend | atrion_inbox.group_inbox | Legt einen Eintrag des Eingangs an. ([REST](../../api/referenz/eingang/inbox_entry_create.md)) |
| `inbox_entry_file` | schreibend | atrion_inbox.group_inbox | Legt ein Dokument des Eingangs bei seinen Datensätzen ab, mit einer Referenz. ([REST](../../api/referenz/eingang/inbox_entry_file.md)) |
| `inbox_entry_read` | lesend | atrion_inbox.group_inbox | Liest einen Eintrag des Eingangs über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/eingang/inbox_entry_read.md)) |
| `inbox_entry_retry` | schreibend | atrion_inbox.group_inbox | Liest und erkennt ein Dokument des Eingangs im Hintergrund noch einmal, gründlicher als beim ersten Mal: nach einem Fehler oder wenn Text oder Daten falsch sind. ([REST](../../api/referenz/eingang/inbox_entry_retry.md)) |
| `inbox_entry_search` | lesend | atrion_inbox.group_inbox | Sucht Einträge des Eingangs nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/eingang/inbox_entry_search.md)) |
| `inbox_entry_take_back` | schreibend | atrion_inbox.group_inbox | Nimmt ein abgelegtes Dokument in den Eingang zurück, zum Beispiel wenn es beim falschen Mandat abgelegt wurde: Kein Datensatz zeigt es mehr, seine Referenz bleibt. ([REST](../../api/referenz/eingang/inbox_entry_take_back.md)) |
| `inbox_entry_text` | lesend | atrion_inbox.group_inbox | Liest den Text eines Dokuments des Eingangs in Teilen von 8000 Zeichen, dazu das E-Mail, mit dem es kam. ([REST](../../api/referenz/eingang/inbox_entry_text.md)) |
| `inbox_entry_update` | schreibend | atrion_inbox.group_inbox | Ändert Felder des Eintrags des Eingangs. ([REST](../../api/referenz/eingang/inbox_entry_update.md)) |
| `inbox_rule_read` | lesend | atrion_inbox.group_inbox | Liest eine Regel des Eingangs über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/eingang/inbox_rule_read.md)) |
| `inbox_rule_search` | lesend | atrion_inbox.group_inbox | Sucht Regeln des Eingangs nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/eingang/inbox_rule_search.md)) |
| `inbox_rule_update` | schreibend | atrion Administrator | Ändert Felder der Regel des Eingangs. ([REST](../../api/referenz/eingang/inbox_rule_update.md)) |
