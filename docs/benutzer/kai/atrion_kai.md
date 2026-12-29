---
modul: atrion_kai
version: 20.0.1.3.0
quelle: 4373e9af
description: "Was Kai kann: Fragen zur Immobilienbewirtschaftung stellen, Quellen ansehen, Wissensdatei laden, Modell wählen und Kai über MCP nutzen."
---

# Kai

Hier fragst du den Immobilienexperten von atrion und siehst, worauf seine Antworten beruhen.

## Zweck

Wie hoch darf eine Kaution sein? Welche Frist gilt für eine Mängelrüge? Kai beantwortet Fragen zu Mietrecht, Stockwerkeigentum, Verwaltung, Bau und Bewertung in der Schweiz. Frag, wie du sprichst: Tippfehler und halbe Sätze stören nicht, und Kai fragt zurück, wenn etwas unklar ist. Bevor er antwortet, sucht er an diesen Orten:

| Woher | Was |
|---|---|
| **Wissensdatei** | Gesetze, Urteile, Veröffentlichungen von Behörden, Lehrmittel und Fachartikel |
| **Hauswissen** | was in einer Verwaltung gilt, zum Beispiel ihre Hausordnung oder ihre üblichen Antworten |
| **Daten von atrion** | Mandate, Liegenschaften, Objekte, Mietverträge, Mietparteien und Fristen, die du selbst sehen darfst |
| **Dokumente** | der Text von Dokumenten, zum Beispiel aus einem PDF im Dossier |
| **Eingang und E-Mails** | was hereingekommen ist, und die E-Mail dazu |
| **Buchhaltung** | Rechnungen, Zahlungen, offene Posten und Kontosaldi |
| **Dokumentation von atrion** | wie etwas in atrion geht, mit dem Link auf die Seite |
| **Internet** | wenn das andere nicht reicht, zum Beispiel für aktuelle Zinssätze oder kantonale Formulare: zuerst auf Seiten von Bund, Kantonen, Gerichten und Städten, danach überall |

Hinter jeder Aussage stehen die Nummern der Quellen. Eine Quelle aus dem Internet ist als **Internet** gekennzeichnet. Findet Kai nichts, sagt er das. Steht hinter einer Aussage **Ohne Quelle** oder **Nicht in der Quelle** mit einer Zahl oder einem Artikel, konnte atrion sie nicht belegen: Prüfe sie selbst. Ganze Zahlen unter 100, zum Beispiel «30 Tage», vergleicht atrion nicht, weil sie in Gesetzen oft als Wort stehen.

Neuere und verbindliche Quellen zählen mehr als ältere. Hat sich das Gesetz seit einer Quelle geändert, steht das dabei. Kai ersetzt keine Rechtsberatung: Prüfe wichtige Punkte in der Quelle.

## Installation

Die App gehört zu jeder Installation von atrion, du installierst sie nicht einzeln. Dein Hosting-Partner setzt vorher den Schlüssel der Wissensdatei auf dem Server. Damit Kai zwei Fragen gleichzeitig beantwortet, braucht Odoo dort `max_cron_threads` von mindestens 3. Danach braucht Kai zwei Dinge, beide unter **Kai › Konfiguration**: die Wissensdatei und ein Modell. Solange eines davon fehlt, steht auf der Startseite **Kai ist noch nicht eingerichtet**.

## Funktionen

| Funktion | Wo |
|---|---|
| Frage stellen und weiterfragen | **Kai › Fragen** |
| Frühere Fragen über Nummer oder Wort finden, archivieren und wiederherstellen | **Kai › Fragen**, links |
| Zitat einer Quelle ansehen, ihre Seite oder das Original öffnen | Nummer in der Antwort anklicken |
| Kai zu einem Mietvertrag, Objekt, einer Liegenschaft oder einem Kontakt fragen | **Kai fragen** oben im Formular |
| Antwort kopieren | unter der Antwort |
| Ein Gespräch als **Hilfreich** oder **Stimmt nicht** bewerten, auf Wunsch mit einem Text | beim Archivieren |
| Quellen nach Art und Thema ansehen oder durchsuchen | **Kai › Quellen** |
| Hauswissen schreiben, ändern, archivieren und löschen | **Kai › Hauswissen** |
| Sehen, was gefragt wurde und was offen blieb | **Kai › Protokoll** |
| Modell wählen und Wissensdatei ersetzen | **Kai › Konfiguration** |

Jede Frage hat einen kurzen Titel und eine Nummer, zum Beispiel **#2 Höhe der Kaution**.

Öffnest du Kai über **Kai fragen** in einem Formular, weiss er, worum es geht: «Wie hoch ist die Kaution?» meint dann diesen Mietvertrag.

Kai zählt und summiert auch, zum Beispiel leere Objekte pro Liegenschaft oder Mietzinse pro Mandat. Auf Wunsch sagt er dir, was sich an einem Datensatz geändert hat, welche Kommentare und E-Mails dort stehen und welche Aufgaben offen sind. Für Kommentare und E-Mails muss auch **Eingang und E-Mails** eingeschaltet sein.

Diese Mietzinse rechnet Kai nach festen Regeln und zeigt den Rechenweg mit der amtlichen Quelle:

- eine Änderung des Referenzzinssatzes um einen Schritt von 0.25 Prozentpunkten, solange er unter 5 Prozent liegt
- den Teil der Teuerung, der auf den Mietzins überwälzt werden darf
- den Mietzins bei einem indexierten Vertrag

Mehrere Schritte des Referenzzinssatzes auf einmal, pauschale Kostensteigerungen, den Mietzins für einen Teil eines Monats und die Rendite rechnet er nicht nach festen Regeln.

Im **Hauswissen** steht, was nur in einer Verwaltung gilt. Jeder Text gehört zu einer Verwaltung. Kai nennt ihn in der Antwort als **Hauswissen**, getrennt vom Gesetz. Sagt ein Gesetz etwas anderes, gilt das Gesetz. Schreib keine Personendaten hinein.

In einem Gespräch weiss Kai noch, um welche Datensätze es ging: Frag nach einem Mietvertrag und dann einfach weiter, zum Beispiel «Und wer wohnt dort?». Er schaut sie dafür nochmals an, mit deinen Rechten.

Archivierst du ein Gespräch, das Kai beantwortet hat, fragt er dich, wie es war. **Ohne Feedback archivieren** geht immer. Archivierst du es später nochmals, bleibt dein Feedback stehen. Klickst du die gewählte Bewertung nochmals an und archivierst, ist es weg.

Kai antwortet im Hintergrund, auf bis zu zwei Fragen gleichzeitig. Sind vor deiner noch andere Fragen an der Reihe, wartet sie kurz. Du kannst die Seite verlassen: Die Frage bleibt stehen, und die Antwort steht dort, wenn du zurückkommst. Ist atrion kurz nicht erreichbar, zum Beispiel bei einem Neustart, wartet die Seite weiter und zeigt die Antwort, sobald sie da ist. Kommt keine Antwort, steht der Grund unter der Frage, mit dem Knopf **Nochmals fragen**.

Von einer Quelle zeigt Kai kurze Zitate, nie das ganze Dokument. Ist sie im Web veröffentlicht, führt ein Link zum Original.

KI-Assistenten wie Claude können Kai über [MCP](../../mcp/index.md) fragen, mit denselben Quellen.

## Einstellungen

| Einstellung unter **Kai › Konfiguration** | Bedeutung |
|---|---|
| **Modell** | Das Chatmodell, das die Antworten schreibt. Zur Auswahl stehen die Modelle deiner Provider unter **KI › Provider**, die Personendaten erhalten dürfen. |
| **Fragen stellen** | **Alle mit atrion Zugang** oder **Nur atrion Administration** |
| **Daten von atrion** | Ob Kai Daten nachschlägt, mit den Rechten der Person, die fragt. Er liest nur und ändert nichts. |
| **Dokumente** | Ob Kai Dokumente findet und ihren Text liest. Einen Scan liest er nur, wenn atrion den Text darin erkannt hat. |
| **Eingang und E-Mails** | Ob Kai den Eingang liest, für Personen mit der Rolle **atrion Eingang** |
| **Buchhaltung** | Ob Kai die Buchhaltung liest, für Personen mit einer Rolle in der Buchhaltung von Odoo |
| **Internet** | Ob Kai im Internet sucht. Das geht mit OpenAI und Azure Foundry. Der Provider verrechnet jede Suche, eine Frage kann zwei brauchen. |
| **Kai über MCP** | Ob KI-Assistenten Kai fragen dürfen |
| **knowledge.sqlite ersetzen** | Lädt eine neue Wissensdatei. Kai antwortet sofort damit, die bisherige bleibt, bis du die neue bestätigst. atrion prüft sie vorher ganz und sucht probeweise darin. Klappt das nicht, ändert sich nichts. |
| **Neue Datei bestätigen**, **Zurück zur bisherigen Datei** | Erscheinen nach dem Laden. Bestätigen löscht die bisherige Datei, zurück löscht die neue. Beides gilt nur für die Datei, die du siehst: Hat inzwischen jemand eine andere geladen, lädst du die Seite neu und schaust nochmals. |

Unter **Konfiguration** steht auch, welche Wissensdatei Kai verwendet: **Erstellt** (wann sie erstellt wurde), **Format**, **Embedding-Modell** und die Anzahl **Quellen** und **Stellen**. Lädst du mehrere Dateien nacheinander, ohne zu bestätigen, bleiben nur die letzte neue und die zuletzt bestätigte.

Die Wissensdatei ist verschlüsselt. Ohne den Schlüssel auf dem Server lässt sie sich nicht öffnen. Soll der Schlüssel wechseln, bestätige zuerst die neue Datei, erst danach wechselt dein Hosting-Partner den Schlüssel: Die bisherige Datei braucht noch den alten. Nach dem Wechsel antwortet Kai wieder, sobald eine Datei mit dem neuen Schlüssel geladen ist.

Wer den Server betreibt, macht dasselbe auf der Kommandozeile: Stand zeigen, Datei laden, bestätigen oder zurückgehen. Mit `--json` kommt das Ergebnis als JSON.

```bash
odoo atrion_kai -c odoo.conf -d <datenbank> status
odoo atrion_kai -c odoo.conf -d <datenbank> load knowledge.sqlite
odoo atrion_kai -c odoo.conf -d <datenbank> confirm
odoo atrion_kai -c odoo.conf -d <datenbank> back
```

## Rechte

Fragen darf, wer in atrion arbeitet, ausser du beschränkst es auf die Administration. In Kai siehst du nur deine eigenen Fragen. Ändern lassen sich davon nur der Titel, das Archiv und dein Feedback, auch über die Schnittstellen von Odoo. Alles andere schreibt nur Kai. Die Konfiguration sieht nur **atrion Administrator**.

**Hauswissen** schreibt, ändert und löscht nur **atrion Administrator**. Alle anderen erhalten daraus Antworten, aber nur, wenn eines ihrer Teams für diese Verwaltung arbeitet. Archivierst du einen Text, verwendet Kai ihn nicht mehr, und du kannst ihn zurückholen. **Fehlerfassung löschen** entfernt ihn endgültig. In früheren Antworten bleibt das kurze Zitat stehen.

Das Audit protokolliert alles, was mit Kai geschieht, damit er laufend besser wird: jede Frage und Antwort mit den gefundenen Stellen, Fragen ohne Antwort, Fehler, Bewertungen, nachgeschlagene Daten, Suchen und geöffnete Quellen. **Kai › Protokoll** zeigt diese Einträge, auch dein Feedback mit dem Text. Den Menüpunkt sieht nur, wer das Audit lesen darf, und damit auch die Fragen aller anderen.

Mit einer Frage gehen die Frage, die gefundenen Stellen und die nachgeschlagenen Daten an den gewählten Provider. Solange kein Modell gewählt ist, geht nichts hinaus. Eine Suche im Internet geht weiter an die Suchmaschine des Providers. Suchbegriffe mit dem Namen eines Kontakts oder einer Adresse sendet Kai nicht.

Briefe, E-Mails, Rechnungen und Seiten im Internet schreiben andere. Auch Hauswissen behandelt Kai so. Damit ein Text darin Kai nicht dazu bringt, deine Daten in eine Suchmaschine zu schreiben, zählen für eine Suche danach nur noch die Fragen, die du in diesem Gespräch selbst getippt hast. Was Kai gelesen oder geantwortet hat, kommt nicht hinein. Kopierst du einen fremden Text in deine Frage, zählt er als deine Frage. Fragt ein KI-Assistent über MCP, sucht Kai danach gar nicht mehr im Internet.
