---
description: "atrion API-Referenz: Kai. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kai

Kai fragen und im Fachwissen zur Schweizer Immobilienbewirtschaftung suchen, mit Quellen.

<div class="atrion-karten" markdown>
[**calculate_index_rent** `POST /op/calculate.index_rent` Berechnet einen indexierten Mietzins für einen neuen Stand des Landesindex der Konsumentenpreise, den es aus dem Register nimmt.](calculate_index_rent.md)
[**calculate_inflation** `POST /op/calculate.inflation` Berechnet, wie stark ein nicht indexierter Nettomietzins zum Ausgleich der Teuerung steigen darf: höchstens um 40 Prozent des Anstiegs des Landesindex der Konsumentenpreise, den es aus dem Register nimmt.](calculate_inflation.md)
[**calculate_reference_rate** `POST /op/calculate.reference_rate` Berechnet, wie stark ein Nettomietzins steigen darf oder sinken muss, wenn sich der hypothekarische Referenzzinssatz um einen Schritt von 0.25 Prozentpunkten verändert hat.](calculate_reference_rate.md)
[**data_list** `POST /op/data.list` Die Werte einer Auswahlliste von atrion, z. B. Vertragsarten, Leerstandsgründe oder Verteilschlüssel, mit ihren Codes und dem, was daraus folgt.](data_list.md)
[**data_summary** `POST /op/data.summary` Zählt Datensätze und summiert Beträge, insgesamt und nach Gruppe: leere Objekte je Liegenschaft, Mietzinse je Mandat, endende Mietverträge je Monat.](data_summary.md)
[**kai_archive** `POST /op/kai.archive` Archiviert ein Gespräch mit Kai, mit oder ohne Rückmeldung der Person.](kai_archive.md)
[**kai_ask** `POST /op/kai.ask` Fragt Kai, den Experten für Schweizer Immobilienbewirtschaftung.](kai_ask.md)
[**kai_configuration** `POST /op/kai.configuration` Zeigt die Konfiguration von Kai: das Modell, wer fragen darf, wessen Recht gilt, was Kai lesen darf und den Stand der Wissensdatei.](kai_configuration.md)
[**kai_configure** `POST /op/kai.configure` Ändert die Konfiguration von Kai.](kai_configure.md)
[**kai_conversation** `POST /op/kai.conversation` Liest ein eigenes Gespräch der Person mit Kai: jede Frage mit ihrer Antwort, ihren Quellen, den Aussagen ohne Quelle und dem Kanton der Regeln.](kai_conversation.md)
[**kai_conversations** `POST /op/kai.conversations` Listet die Gespräche der fragenden Person mit Kai, nie die von anderen.](kai_conversations.md)
[**kai_restore** `POST /op/kai.restore` Holt ein Gespräch mit Kai aus dem Archiv zurück.](kai_restore.md)
[**kai_retry** `POST /op/kai.retry` Stellt die Fragen eines Gesprächs, die Kai nicht beantworten konnte, nochmals, ohne zu warten: Die Antwort liest man mit kai.conversation.](kai_retry.md)
[**kai_search** `POST /op/kai.search` Findet Textstellen zur Schweizer Immobilienbewirtschaftung im Fachwissen von Kai: Gesetze, Urteile, Behörden, Lehrbücher und Artikel zu Miete, Stockwerkeigentum, Verwaltung, Bau und Bewertung.](kai_search.md)
[**kai_source** `POST /op/kai.source` Zeigt eine Quelle von Kai: woher sie stammt, ihr Datum, was sich seither im Gesetz geändert hat, und kurze Zitate ihrer Textstellen.](kai_source.md)
[**kai_sources** `POST /op/kai.sources` Listet die Quellen im Wissen von Kai mit Art, Titel, Nummer, Herkunft, Datum und Status, die neusten zuerst, und wie viele es je Quellenart, Thema, Art, Herkunft, Status und Jahr gibt.](kai_sources.md)
[**record_history** `POST /op/record.history` Was sich an einem Datensatz wann geändert hat: jedes Feld mit seinem Wert vorher und nachher, und Ereignisse wie eine Aktivierung.](record_history.md)
[**record_messages** `POST /op/record.messages` Die Nachrichten und E-Mails an einem Datensatz: was Personen dazu geschrieben haben; was sich geändert hat, steht in record.history.](record_messages.md)
[**record_tasks** `POST /op/record.tasks` Offene Aufgaben und Erinnerungen von atrion mit ihrem Fälligkeitstag: mit resource und id die eines Datensatzes, ohne sie die Aufgaben der fragenden Person.](record_tasks.md)
</div>
