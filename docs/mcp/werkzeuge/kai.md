---
description: "MCP-Werkzeuge von atrion für Kai: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kai

Kai fragen und im Fachwissen zur Schweizer Immobilienbewirtschaftung suchen, mit Quellen. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `calculate_index_rent` | lesend | atrion User | Berechnet einen indexierten Mietzins für einen neuen Stand des Landesindex der Konsumentenpreise, den es aus dem Register nimmt. ([REST](../../api/referenz/kai/calculate_index_rent.md)) |
| `calculate_inflation` | lesend | atrion User | Berechnet, wie stark ein nicht indexierter Nettomietzins zum Ausgleich der Teuerung steigen darf: höchstens um 40 Prozent des Anstiegs des Landesindex der Konsumentenpreise, den es aus dem Register nimmt. ([REST](../../api/referenz/kai/calculate_inflation.md)) |
| `calculate_reference_rate` | lesend | atrion User | Berechnet, wie stark ein Nettomietzins steigen darf oder sinken muss, wenn sich der hypothekarische Referenzzinssatz um einen Schritt von 0.25 Prozentpunkten verändert hat. ([REST](../../api/referenz/kai/calculate_reference_rate.md)) |
| `data_list` | lesend | atrion User | Die Werte einer Auswahlliste von atrion, z. B. Vertragsarten, Leerstandsgründe oder Verteilschlüssel, mit ihren Codes und dem, was daraus folgt. ([REST](../../api/referenz/kai/data_list.md)) |
| `data_summary` | lesend | atrion User | Zählt Datensätze und summiert Beträge, insgesamt und nach Gruppe: leere Objekte je Liegenschaft, Mietzinse je Mandat, endende Mietverträge je Monat. ([REST](../../api/referenz/kai/data_summary.md)) |
| `kai_archive` | schreibend | atrion_kai.group_kai | Archiviert ein Gespräch mit Kai, mit oder ohne Rückmeldung der Person. ([REST](../../api/referenz/kai/kai_archive.md)) |
| `kai_ask` | schreibend | atrion_kai.group_kai | Fragt Kai, den Experten für Schweizer Immobilienbewirtschaftung. ([REST](../../api/referenz/kai/kai_ask.md)) |
| `kai_configuration` | lesend | atrion Administrator | Zeigt die Konfiguration von Kai: das Modell, wer fragen darf, wessen Recht gilt, was Kai lesen darf und den Stand der Wissensdatei. ([REST](../../api/referenz/kai/kai_configuration.md)) |
| `kai_configure` | schreibend | atrion Administrator | Ändert die Konfiguration von Kai. ([REST](../../api/referenz/kai/kai_configure.md)) |
| `kai_conversation` | lesend | atrion_kai.group_kai | Liest ein eigenes Gespräch der Person mit Kai: jede Frage mit ihrer Antwort, ihren Quellen, den Aussagen ohne Quelle und dem Kanton der Regeln. ([REST](../../api/referenz/kai/kai_conversation.md)) |
| `kai_conversations` | lesend | atrion_kai.group_kai | Listet die Gespräche der fragenden Person mit Kai, nie die von anderen. ([REST](../../api/referenz/kai/kai_conversations.md)) |
| `kai_restore` | schreibend | atrion_kai.group_kai | Holt ein Gespräch mit Kai aus dem Archiv zurück. ([REST](../../api/referenz/kai/kai_restore.md)) |
| `kai_retry` | schreibend | atrion_kai.group_kai | Stellt die Fragen eines Gesprächs, die Kai nicht beantworten konnte, nochmals, ohne zu warten: Die Antwort liest man mit kai.conversation. ([REST](../../api/referenz/kai/kai_retry.md)) |
| `kai_search` | lesend | atrion_kai.group_kai | Findet Textstellen zur Schweizer Immobilienbewirtschaftung im Fachwissen von Kai: Gesetze, Urteile, Behörden, Lehrbücher und Artikel zu Miete, Stockwerkeigentum, Verwaltung, Bau und Bewertung. ([REST](../../api/referenz/kai/kai_search.md)) |
| `kai_source` | lesend | atrion_kai.group_kai | Zeigt eine Quelle von Kai: woher sie stammt, ihr Datum, was sich seither im Gesetz geändert hat, und kurze Zitate ihrer Textstellen. ([REST](../../api/referenz/kai/kai_source.md)) |
| `kai_sources` | lesend | atrion_kai.group_kai | Listet die Quellen im Wissen von Kai mit Art, Titel, Nummer, Herkunft, Datum und Status, die neusten zuerst, und wie viele es je Quellenart, Thema, Art, Herkunft, Status und Jahr gibt. ([REST](../../api/referenz/kai/kai_sources.md)) |
| `record_history` | lesend | atrion User | Was sich an einem Datensatz wann geändert hat: jedes Feld mit seinem Wert vorher und nachher, und Ereignisse wie eine Aktivierung. ([REST](../../api/referenz/kai/record_history.md)) |
| `record_messages` | lesend | atrion User | Die Nachrichten und E-Mails an einem Datensatz: was Personen dazu geschrieben haben; was sich geändert hat, steht in record.history. ([REST](../../api/referenz/kai/record_messages.md)) |
| `record_tasks` | lesend | atrion User | Offene Aufgaben und Erinnerungen von atrion mit ihrem Fälligkeitstag: mit resource und id die eines Datensatzes, ohne sie die Aufgaben der fragenden Person. ([REST](../../api/referenz/kai/record_tasks.md)) |
