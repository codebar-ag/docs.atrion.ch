---
modul: atrion_ai
version: 20.0.1.1.0
quelle: 04a4eee
description: "Die App KI: KI-Provider und ihre Schlüssel verwalten, Verwendungen festlegen und den Token-Verbrauch jedes KI-Aufrufs nachvollziehen."
---

# KI

Hier legst du fest, welche KI atrion und seine Programme nutzen, und siehst, wie viele Tokens dabei verbraucht werden.

## Zweck

Programme wie der atrion Importer fragen eine KI um Rat, zum Beispiel wie ein Datensatz zu korrigieren ist, den atrion beim Import ablehnt. Welche KI das ist, entscheidest du an einer Stelle in atrion: Du erfasst die **Provider** (OpenAI, Anthropic oder einen Dienst mit der Schnittstelle von OpenAI), hinterlegst ihren Schlüssel und wählst je **Verwendung** Provider und Modell. Ob ein Provider Personendaten bekommen darf, hältst du beim Provider fest; erlaube es nur, wenn mit ihm ein Vertrag zur Auftragsbearbeitung besteht, denn er erhält dann Werte aus Datensätzen; Verwendungen, die Personendaten senden, lassen nur solche Provider zu.

atrion fragt selbst keine KI. Die Programme rufen den Provider selbst auf und melden atrion nach jedem Aufruf die verbrauchten Tokens. So siehst du unter **Token-Verbrauch** an einem Ort, welcher Provider und welches Modell wie viel gebraucht hat, für welche Verwendung, von wem und aus welchem Programm. Schickt das Programm die Einzelheiten mit, siehst du pro Aufruf auch, was gefragt wurde, was zurückkam, ob ein Fehler auftrat, wie lange der Aufruf dauerte und um welche Datensätze es ging. atrion entfernt dabei alles, was wie ein Schlüssel aussieht, kürzt lange Texte und löscht Frage, Antwort und Fehler nach einer einstellbaren Frist; die Zahlen bleiben.

## Installation

Unter **Apps** nach *atrion AI* suchen und installieren. Hängt an `atrion` und `atrion_api`. Bevor du den ersten Schlüssel hinterlegst, muss dein Hosting-Partner den Serverschlüssel für die Verschlüsselung der Schlüssel setzen; ohne ihn lässt atrion keinen Schlüssel speichern.

Einen neuen OpenAI-Schlüssel, zum Beispiel wenn der alte abgelaufen ist, setzt du unter **Administration › Schnittstellen › KI › Provider**. Richtet dein Hosting-Partner die Instanz ein, setzt er ihn stattdessen über den Einrichtungswert `ATRION_OPEN_AI_SECRET_KEY` und führt danach `odoo atrion_setup` aus; ein zweiter Lauf ändert nur, was abweicht. Auch dafür braucht es den Serverschlüssel `ATRION_AI_SECRET_KEY`.

## Funktionen

| Funktion | Wo |
|---|---|
| Provider erfassen, prüfen und ihren Schlüssel setzen | **Administration › Schnittstellen › KI › Provider** |
| Je Verwendung Provider und Modell wählen, Verwendung ein- und ausschalten | **Administration › Schnittstellen › KI › Verwendungen** |
| Token-Verbrauch je Aufruf ansehen, summieren und auswerten, als Liste, Pivot oder Grafik | **Administration › Schnittstellen › KI › Token-Verbrauch** |
| Einzelheiten eines Aufrufs ansehen: Anfrage, Antwort, Fehler, Dauer und Datensatz | **Administration › Schnittstellen › KI › Token-Verbrauch**, Aufruf öffnen |
| Nachvollziehen, wann welches Programm einen Schlüssel abgerufen hat | **Administration › Schnittstellen › KI › Schlüsselabrufe** |

Im **Token-Verbrauch** gruppierst du nach Provider, Modell, Verwendung, Benutzer:in, Quelle, Status oder Monat; die Liste zeigt die Summen der Eingabe- und Ausgabe-Tokens und die durchschnittliche Dauer. Mit dem Filter **Fehler** findest du die Aufrufe, bei denen der Provider nicht geantwortet hat. Ein Klick auf einen Aufruf öffnet seine Einzelheiten mit den Reitern **Fehler**, **Anfrage** und **Antwort**. Beim Provider und bei der Verwendung führt die Schaltfläche **Token-Verbrauch** direkt zu deren Aufrufen.

Unter **Administration › Schnittstellen › KI › Verwendungen** wählst du das **Modell** aus der Liste des Providers, sobald seine Prüfung die Modelle gelesen hat; die Liste zeigt nur Modelle der passenden Art. Ein Modell, das die Liste nicht zeigt, trägst du unter **Anderes Modell** ein. Ohne Liste ist das Modell ein freies Feld. Lässt du es leer, zeigt atrion als Platzhalter das Modell, das stattdessen gilt, zum Beispiel «(vom Provider)». Die Spalte **Verwendetes Modell** zeigt, welches Modell tatsächlich genommen wird. Bietet der Provider das gewählte Modell nicht an, ist die Verwendung nicht bereit, mit dem Grund **Modell vom Provider nicht angeboten**.

Ist eine Verwendung nicht bereit, nennt die Spalte **Warum nicht bereit** unter **Administration › Schnittstellen › KI › Verwendungen** den Grund. Beim Provider unterscheidet atrion drei Fälle:

| Grund | Was los ist | Was du tust |
|---|---|---|
| **Provider lehnt seinen Schlüssel ab** | Der Provider antwortet, nimmt den Schlüssel aber nicht an, zum Beispiel weil er abgelaufen ist. Der Provider steht auf **Schlüssel abgelehnt**. | Unter **Administration › Schnittstellen › KI › Provider** einen neuen Schlüssel setzen und den Provider prüfen. |
| **Provider noch nicht geprüft** | Der Provider wurde nie geprüft. | Unter **Administration › Schnittstellen › KI › Provider** den Provider prüfen. |
| **Provider nicht erreichbar** | atrion erreicht den Provider nicht. | Unter **Administration › Schnittstellen › KI › Provider** die Adresse des Providers prüfen. |

Hat eine Verwendung keinen eigenen Provider und funktioniert keiner, zeigt sie den Grund des ersten aktiven Providers, der ihre Daten bekommen darf. **Kein Provider** heisst, dass kein Provider aktiv ist. Ein Programm wie der atrion Importer bekommt für eine Verwendung, die nicht bereit ist, keinen Schlüssel, sondern den Grund und einen Satz, was in atrion zu tun ist, in seiner Sprache.

## Einstellungen

Unter **Administration › Schnittstellen › KI › Einstellungen** legst du fest, wie lange ein abgerufener Schlüssel gültig ist, wie oft eine Person ihn je Stunde abrufen darf, ab wie vielen Abrufen in zehn Minuten die Administration gewarnt wird und, unter **Token-Verbrauch**, wie viele Tage Anfrage, Antwort und Fehler eines Aufrufs aufbewahrt werden (Standard 30). Mit **Nur Zählungen** speichert atrion gar keine Texte, nur Tokens, Dauer und Status.

## Rechte

Die App gehört zu **atrion Administrator**. Nur diese Personen sehen sie, erfassen Provider, setzen Schlüssel, wählen Verwendungen und sehen den Token-Verbrauch. Ein Programm, das KI nutzt, braucht einen API-Client, dessen Benutzer **atrion Administrator** ist und schreiben darf: damit holt es den Schlüssel des Providers und meldet seine Tokens. Den Schlüssel selbst zeigt atrion nie an, nur seine letzten vier Zeichen. Den Token-Verbrauch kann niemand ändern oder löschen; nur atrion leert Anfrage, Antwort und Fehler nach der eingestellten Frist. Über die Schnittstellen (REST, MCP) gibt atrion nur Zahlen, Status, Dauer und Datensatz heraus, nie die Texte.
