---
modul: atrion_ai
version: 20.0.1.0.0
quelle: a0c54b6
description: "Die App AI: KI-Provider und ihre Schlüssel verwalten, Verwendungen festlegen und den Token-Verbrauch jedes KI-Aufrufs nachvollziehen."
---

# AI

Hier legst du fest, welche KI atrion und seine Programme nutzen, und siehst, wie viele Tokens dabei verbraucht werden.

## Zweck

Programme wie der atrion Importer fragen eine KI um Rat, zum Beispiel wie ein Datensatz zu korrigieren ist, den atrion beim Import ablehnt. Welche KI das ist, entscheidest du an einer Stelle in atrion: Du erfasst die **Provider** (OpenAI, Anthropic oder einen Dienst mit der Schnittstelle von OpenAI), hinterlegst ihren Schlüssel und wählst je **Verwendung** Provider und Modell. Ob ein Provider Personendaten bekommen darf, hältst du beim Provider fest; Verwendungen, die Personendaten senden, lassen nur solche Provider zu.

atrion fragt selbst keine KI. Die Programme rufen den Provider selbst auf und melden atrion nach jedem Aufruf die verbrauchten Tokens. So siehst du unter **Token-Verbrauch** an einem Ort, welcher Provider und welches Modell wie viel gebraucht hat, für welche Verwendung, von wem und aus welchem Programm. Gespeichert werden nur die Zahlen, nie die Frage oder die Antwort.

## Installation

Unter **Apps** nach *atrion AI* suchen und installieren. Hängt an `atrion` und `atrion_api`. Bevor du den ersten Schlüssel hinterlegst, muss dein Hosting-Partner den Serverschlüssel für die Verschlüsselung der Schlüssel setzen; ohne ihn lässt atrion keinen Schlüssel speichern.

## Funktionen

| Funktion | Wo |
|---|---|
| Provider erfassen, prüfen und ihren Schlüssel setzen | **AI › Provider** |
| Je Verwendung Provider und Modell wählen, Verwendung ein- und ausschalten | **AI › Verwendungen** |
| Token-Verbrauch je Aufruf ansehen, summieren und auswerten, als Liste, Pivot oder Grafik | **AI › Token-Verbrauch** |
| Nachvollziehen, wann welches Programm einen Schlüssel abgerufen hat | **AI › Schlüsselabrufe** |

Im **Token-Verbrauch** gruppierst du nach Provider, Modell, Verwendung, Benutzer:in, Quelle oder Monat; die Liste zeigt die Summen der Eingabe- und Ausgabe-Tokens. Beim Provider und bei der Verwendung führt die Schaltfläche **Token-Verbrauch** direkt zu deren Aufrufen.

## Einstellungen

Unter **AI › Einstellungen** legst du fest, wie lange ein abgerufener Schlüssel gültig ist, wie oft eine Person ihn je Stunde abrufen darf, ab wie vielen Abrufen in zehn Minuten die Administration gewarnt wird und ab welchem Alter ein Schlüssel zum Erneuern gemeldet wird.

## Rechte

Die App gehört zu **atrion Administrator**. Nur diese Personen sehen sie, erfassen Provider, setzen Schlüssel, wählen Verwendungen und sehen den Token-Verbrauch. Ein Programm, das KI nutzt, braucht einen API-Schlüssel, dessen Benutzer:in **atrion Administrator** ist und schreiben darf: damit holt es den Schlüssel des Providers und meldet seine Tokens. Den Schlüssel selbst zeigt atrion nie an, nur seine letzten vier Zeichen. Den Token-Verbrauch kann niemand ändern oder löschen.
