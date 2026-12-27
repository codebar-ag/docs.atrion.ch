---
modul: atrion_kai
version: 20.0.1.0.0
quelle: 0272daf
description: "Was KAI kann: Fragen zur Immobilienbewirtschaftung stellen, Quellen ansehen, Wissensdatei laden, Modell wählen und KAI über MCP nutzen."
---

# KAI

Hier fragst du den Immobilienexperten von atrion und siehst, worauf seine Antworten beruhen.

## Zweck

Wie hoch darf eine Kaution sein? Welche Frist gilt für eine Mängelrüge? KAI beantwortet Fragen zu Mietrecht, Stockwerkeigentum, Verwaltung, Bau und Bewertung in der Schweiz. Er antwortet nur aus seiner **Wissensdatei**: Gesetze, Urteile, Veröffentlichungen von Behörden, Lehrmittel und Fachartikel. Hinter jeder Aussage stehen die Nummern der Quellen. Findet KAI nichts, sagt er das.

Neuere und verbindliche Quellen zählen mehr als ältere. Hat sich das Gesetz seit einer Quelle geändert, steht das dabei. KAI ersetzt keine Rechtsberatung: Prüfe wichtige Punkte in der Quelle.

## Installation

Unter **Apps** nach *atrion KAI* suchen und installieren. Hängt an `atrion_ai`. Dein Hosting-Partner setzt vorher den Schlüssel der Wissensdatei auf dem Server. Danach braucht KAI zwei Dinge, beide unter **KAI › Konfiguration**: die Wissensdatei und ein Modell.

## Funktionen

| Funktion | Wo |
|---|---|
| Frage stellen und weiterfragen | **KAI › Fragen** |
| Frühere Fragen über Nummer oder Wort finden, archivieren und wiederherstellen | **KAI › Fragen**, links |
| Zitat einer Quelle ansehen, ihre Seite oder das Original öffnen | Nummer in der Antwort anklicken |
| Antwort kopieren oder als **Hilfreich** oder **Stimmt nicht** markieren | unter der Antwort |
| Alle Quellen durchsuchen, mit Thema, Art und Stand | **KAI › Quellen** |
| Sehen, was gefragt wurde und was offen blieb | **KAI › Protokoll** |
| Modell wählen und Wissensdatei ersetzen | **KAI › Konfiguration** |

Jede Frage hat einen kurzen Titel und eine Nummer, zum Beispiel **#2 Höhe der Mietkaution**.

Von einer Quelle zeigt KAI kurze Zitate, nie das ganze Dokument. Ist sie im Web veröffentlicht, führt ein Link zum Original.

KI-Assistenten wie Claude können KAI über [MCP](../../mcp/index.md) fragen, mit denselben Quellen.

## Einstellungen

| Einstellung unter **KAI › Konfiguration** | Bedeutung |
|---|---|
| **Modell** | Das Chatmodell, das die Antworten schreibt. Zur Auswahl stehen die Modelle deiner Provider unter **KI › Provider**, die Personendaten erhalten dürfen. |
| **Fragen stellen** | **Alle mit atrion Zugang** oder **Nur atrion Administration** |
| **KAI über MCP** | Ob KI-Assistenten KAI fragen dürfen |
| **knowledge.sqlite ersetzen** | Lädt eine neue Wissensdatei. Sie ersetzt die bisherige; kann atrion sie nicht lesen, bleibt die bisherige. |

Die Wissensdatei ist verschlüsselt. Ohne den Schlüssel auf dem Server lässt sie sich nicht öffnen.

## Rechte

Fragen darf, wer in atrion arbeitet, ausser du beschränkst es auf die Administration. In KAI siehst du nur deine eigenen Fragen. Die Konfiguration sieht nur **atrion Administrator**.

Das Audit protokolliert alles, was mit KAI geschieht, damit er laufend besser wird: jede Frage und Antwort mit den gefundenen Stellen, Fragen ohne Antwort, Fehler, Bewertungen, Suchen und geöffnete Quellen. **KAI › Protokoll** zeigt diese Einträge. Den Menüpunkt sieht nur, wer das Audit lesen darf, und damit auch die Fragen aller anderen.

Mit einer Frage gehen die Frage und die gefundenen Stellen an den gewählten Provider. Solange kein Modell gewählt ist, geht nichts hinaus. Schreibe keine Namen von Mieter:innen in eine Frage, wenn es sie nicht braucht.
