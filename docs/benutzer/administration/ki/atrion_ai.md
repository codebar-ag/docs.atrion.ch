---
modul: atrion_ai
version: 20.0.1.0.0
quelle: 65d1852
description: "Die App AI: KI-Provider und ihre Schlüssel verwalten, Verwendungen festlegen und den Token-Verbrauch jedes KI-Aufrufs nachvollziehen."
---

# AI

Hier legst du fest, welche KI atrion und seine Programme nutzen, und siehst, wie viele Tokens dabei verbraucht werden.

## Zweck

Programme wie der atrion Importer fragen eine KI um Rat, zum Beispiel wie ein Datensatz zu korrigieren ist, den atrion beim Import ablehnt. Welche KI das ist, entscheidest du an einer Stelle in atrion: Du erfasst die **Provider** (OpenAI, Anthropic oder einen Dienst mit der Schnittstelle von OpenAI), hinterlegst ihren Schlüssel und wählst je **Verwendung** Provider und Modell. Ob ein Provider Personendaten bekommen darf, hältst du beim Provider fest; Verwendungen, die Personendaten senden, lassen nur solche Provider zu.

atrion fragt selbst keine KI. Die Programme rufen den Provider selbst auf und melden atrion nach jedem Aufruf die verbrauchten Tokens. So siehst du unter **Token-Verbrauch** an einem Ort, welcher Provider und welches Modell wie viel gebraucht hat, für welche Verwendung, von wem und aus welchem Programm. Schickt das Programm die Einzelheiten mit, siehst du pro Aufruf auch, was gefragt wurde, was zurückkam, ob ein Fehler auftrat, wie lange der Aufruf dauerte und um welche Datensätze es ging. atrion entfernt dabei alles, was wie ein Schlüssel aussieht, kürzt lange Texte und löscht Frage, Antwort und Fehler nach einer einstellbaren Frist; die Zahlen bleiben.

## Installation

Unter **Apps** nach *atrion AI* suchen und installieren. Hängt an `atrion` und `atrion_api`. Bevor du den ersten Schlüssel hinterlegst, muss dein Hosting-Partner den Serverschlüssel für die Verschlüsselung der Schlüssel setzen; ohne ihn lässt atrion keinen Schlüssel speichern.

## Funktionen

| Funktion | Wo |
|---|---|
| Provider erfassen, prüfen und ihren Schlüssel setzen | **AI › Provider** |
| Je Verwendung Provider und Modell wählen, Verwendung ein- und ausschalten | **AI › Verwendungen** |
| Token-Verbrauch je Aufruf ansehen, summieren und auswerten, als Liste, Pivot oder Grafik | **AI › Token-Verbrauch** |
| Einzelheiten eines Aufrufs ansehen: Anfrage, Antwort, Fehler, Dauer und Datensatz | **AI › Token-Verbrauch**, Aufruf öffnen |
| Nachvollziehen, wann welches Programm einen Schlüssel abgerufen hat | **AI › Schlüsselabrufe** |

Im **Token-Verbrauch** gruppierst du nach Provider, Modell, Verwendung, Benutzer:in, Quelle, Status oder Monat; die Liste zeigt die Summen der Eingabe- und Ausgabe-Tokens und die durchschnittliche Dauer. Mit dem Filter **Fehler** findest du die Aufrufe, bei denen der Provider nicht geantwortet hat. Ein Klick auf einen Aufruf öffnet seine Einzelheiten mit den Reitern **Fehler**, **Anfrage** und **Antwort**. Beim Provider und bei der Verwendung führt die Schaltfläche **Token-Verbrauch** direkt zu deren Aufrufen.

## Einstellungen

Unter **AI › Einstellungen** legst du fest, wie lange ein abgerufener Schlüssel gültig ist, wie oft eine Person ihn je Stunde abrufen darf, ab wie vielen Abrufen in zehn Minuten die Administration gewarnt wird und, unter **Token-Verbrauch**, wie viele Tage Anfrage, Antwort und Fehler eines Aufrufs aufbewahrt werden (Standard 30). Mit **Nur Zählungen** speichert atrion gar keine Texte, nur Tokens, Dauer und Status.

## Rechte

Die App gehört zu **atrion Administrator**. Nur diese Personen sehen sie, erfassen Provider, setzen Schlüssel, wählen Verwendungen und sehen den Token-Verbrauch. Ein Programm, das KI nutzt, braucht einen API-Schlüssel, dessen Benutzer:in **atrion Administrator** ist und schreiben darf: damit holt es den Schlüssel des Providers und meldet seine Tokens. Den Schlüssel selbst zeigt atrion nie an, nur seine letzten vier Zeichen. Den Token-Verbrauch kann niemand ändern oder löschen; nur atrion leert Anfrage, Antwort und Fehler nach der eingestellten Frist. Über die Schnittstellen (REST, MCP) gibt atrion nur Zahlen, Status, Dauer und Datensatz heraus, nie die Texte.
