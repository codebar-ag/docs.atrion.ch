---
modul: atrion_ai
version: 20.0.1.4.0
quelle: 91c879d
description: "Die App KI: KI-Provider und ihre Schlüssel verwalten, Verwendungen festlegen und Kosten und Token-Verbrauch jedes Aufrufs sehen."
---

# KI

Hier legst du fest, welche KI atrion und seine Programme nutzen, und siehst, was sie kostet.

## Zweck

Programme wie der atrion Importer fragen eine KI um Rat, zum Beispiel wie ein Datensatz zu korrigieren ist, den atrion beim Import ablehnt. Welche KI das ist, entscheidest du an einer Stelle in atrion: Du erfasst die **Provider** (OpenAI, Anthropic, Azure Foundry oder einen Dienst mit der Schnittstelle von OpenAI), hinterlegst ihren Schlüssel und wählst je **Verwendung** Provider und Modell. Ob ein Provider Personendaten bekommen darf, hältst du beim Provider fest; erlaube es nur, wenn mit ihm ein Vertrag zur Auftragsbearbeitung besteht, denn er erhält dann Werte aus Datensätzen; Verwendungen, die Personendaten senden, lassen nur solche Provider zu.

Programme rufen den Provider selbst auf und melden atrion nach jedem Aufruf die verbrauchten Tokens. atrion selbst fragt eine KI nur für die Verwendungen **Dokumente erkennen** und **Scans und Fotos lesen** des [Eingangs](../../verwaltung/eingang/atrion_inbox.md), und nur, wenn du dafür einen Provider wählst, der Personendaten erhalten darf. So siehst du unter **Token-Verbrauch** an einem Ort, welcher Provider und welches Modell wie viel gebraucht hat, für welche Verwendung, von wem und aus welchem Programm. Schickt das Programm die Einzelheiten mit, siehst du pro Aufruf auch, was gefragt wurde, was zurückkam, ob ein Fehler auftrat, wie lange der Aufruf dauerte und um welche Datensätze es ging. atrion entfernt dabei alles, was wie ein Schlüssel aussieht, kürzt lange Texte und löscht Frage, Antwort und Fehler nach einer einstellbaren Frist; die Zahlen bleiben.

## Installation

Unter **Apps** nach *atrion AI* suchen und installieren. Hängt an `atrion` und `atrion_api`. Bevor du den ersten Schlüssel hinterlegst, muss dein Hosting-Partner den Serverschlüssel für die Verschlüsselung der Schlüssel setzen; ohne ihn lässt atrion keinen Schlüssel speichern.

Einen neuen OpenAI-Schlüssel, zum Beispiel wenn der alte abgelaufen ist, setzt du unter **KI › Provider**. Richtet dein Hosting-Partner die Instanz ein, setzt er ihn stattdessen über den Einrichtungswert `ATRION_OPEN_AI_SECRET_KEY` und führt danach `odoo atrion_setup` aus; ein zweiter Lauf ändert nur, was abweicht. Auch dafür braucht es den Serverschlüssel `ATRION_AI_SECRET_KEY`.

## Funktionen

| Funktion | Wo |
|---|---|
| [KI-Kosten ansehen](ki-kosten.md): Preis des Providers, Zuschlag und Total, je Jahr, Monat und Aufruf | **KI › Übersicht** |
| Preise je Provider und Modell mit Kurs und Zuschlag | **KI › Preise** |
| Belege je Monat als PDF und Excel | **KI › Monatsbelege** |
| Provider erfassen, prüfen und ihren Schlüssel setzen | **KI › Provider** |
| Je Verwendung Provider und Modell wählen, Verwendung ein- und ausschalten | **KI › Verwendungen** |
| Token-Verbrauch je Aufruf ansehen, summieren und auswerten, als Liste, Pivot oder Grafik | **KI › Token-Verbrauch** |
| Einzelheiten eines Aufrufs ansehen: Anfrage, Antwort, Fehler, Dauer und Datensatz | **KI › Token-Verbrauch**, Aufruf öffnen |
| Nachvollziehen, wann welches Programm einen Schlüssel abgerufen hat | **KI › Schlüsselabrufe** |

**Azure Foundry.** Wähle beim Provider die Schnittstelle **Azure Foundry** und füge als Adresse irgendeine Adresse deiner Ressource ein, auch die lange aus dem Azure-Portal; atrion erkennt die Ressource. Als Modell trägst du den Namen der Bereitstellung in Azure ein. Das geht mit allen Modellen der Ressource, zum Beispiel von OpenAI, Mistral oder Anthropic. Den Schlüssel setzt du mit **Schlüssel setzen**, danach prüfst du den Provider mit **Prüfen**.

**OCR-Modell.** Ein Modell, das Scans und Fotos liest, zum Beispiel Mistral Document AI, trägst du beim Provider unter **OCR-Modell** ein. Benutzt wird es, sobald du den Provider unter **KI › Verwendungen** für **Scans und Fotos lesen** wählst.

Im **Token-Verbrauch** gruppierst du nach Provider, Modell, Verwendung, Benutzer:in, Quelle, Status oder Monat; die Liste zeigt die Summen der Eingabe- und Ausgabe-Tokens, den Preis des Providers, den Zuschlag und die Kosten in CHF. Mit dem Filter **Fehler** findest du die Aufrufe, bei denen der Provider nicht geantwortet hat. Ein Klick auf einen Aufruf öffnet seine Einzelheiten mit den Reitern **Fehler**, **Anfrage** und **Antwort**. Beim Provider und bei der Verwendung führt die Schaltfläche **Token-Verbrauch** direkt zu deren Aufrufen.

Unter **KI › Verwendungen** wählst du das **Modell** aus der Liste des Providers, sobald seine Prüfung die Modelle gelesen hat; die Liste zeigt nur Modelle der passenden Art. Ein Modell, das die Liste nicht zeigt, trägst du unter **Anderes Modell** ein. Ohne Liste ist das Modell ein freies Feld. Lässt du es leer, zeigt atrion als Platzhalter das Modell, das stattdessen gilt, zum Beispiel «(vom Provider)». Die Spalte **Verwendetes Modell** zeigt, welches Modell tatsächlich genommen wird. Bietet der Provider das gewählte Modell nicht an, ist die Verwendung nicht bereit, mit dem Grund **Modell vom Provider nicht angeboten**.

Bei Verwendungen, für die atrion selbst fragt, begrenzt **Aufrufe pro Tag**, wie oft das geschieht; 0 heisst keine Aufrufe. Im **Token-Verbrauch** stehen sie mit Tokens und Dauer, ohne Frage und Antwort.

Ist eine Verwendung nicht bereit, nennt die Spalte **Warum nicht bereit** unter **KI › Verwendungen** den Grund. Beim Provider unterscheidet atrion drei Fälle:

| Grund | Was los ist | Was du tust |
|---|---|---|
| **Provider lehnt seinen Schlüssel ab** | Der Provider antwortet, nimmt den Schlüssel aber nicht an, zum Beispiel weil er abgelaufen ist. Der Provider steht auf **Schlüssel abgelehnt**. | Unter **KI › Provider** einen neuen Schlüssel setzen und den Provider prüfen. |
| **Provider noch nicht geprüft** | Der Provider wurde nie geprüft. | Unter **KI › Provider** den Provider prüfen. |
| **Provider nicht erreichbar** | atrion erreicht den Provider nicht. | Unter **KI › Provider** die Adresse des Providers prüfen. |

Hat eine Verwendung keinen eigenen Provider und funktioniert keiner, zeigt sie den Grund des ersten aktiven Providers, der ihre Daten bekommen darf. **Kein Provider** heisst, dass kein Provider aktiv ist. Ein Programm wie der atrion Importer bekommt für eine Verwendung, die nicht bereit ist, keinen Schlüssel, sondern den Grund und einen Satz, was in atrion zu tun ist, in seiner Sprache. Wo atrion selbst fragt, gilt nur der Provider, den du für diese Verwendung gewählt hast: Ohne ihn zeigt sie **Kein Provider**, auch wenn andere Provider aktiv sind.

## Einstellungen

Unter **KI › Einstellungen** legst du fest, wie lange ein abgerufener Schlüssel gültig ist, wie oft eine Person ihn je Stunde abrufen darf, ab wie vielen Abrufen in zehn Minuten die Administration gewarnt wird und, unter **Token-Verbrauch**, wie viele Tage Anfrage, Antwort und Fehler eines Aufrufs aufbewahrt werden (Standard 30). Mit **Nur Zählungen** speichert atrion gar keine Texte, nur Tokens, Dauer und Status. Den **Zuschlag in Prozent** unter **Kosten** schlägt atrion bei neuen Preisen vor.

## Rechte

Die App gehört zu **atrion Administrator**. Nur diese Personen sehen sie, erfassen Provider, setzen Schlüssel, wählen Verwendungen und sehen den Token-Verbrauch, die Kosten und die Preise mit dem Zuschlag. Preise erfassen und Monate abschliessen dürfen nur Personen mit Administratorrechten in Odoo. Ein Programm, das KI nutzt, braucht einen API-Client, dessen Benutzer **atrion Administrator** ist und schreiben darf: damit holt es den Schlüssel des Providers und meldet seine Tokens. Den Schlüssel selbst zeigt atrion nie an, nur seine letzten vier Zeichen. Den Token-Verbrauch kann niemand ändern oder löschen; nur atrion leert Anfrage, Antwort und Fehler nach der eingestellten Frist. Über die Schnittstellen (REST, MCP) gibt atrion nur Zahlen, Kosten, Status, Dauer und Datensatz heraus, nie die Texte.
