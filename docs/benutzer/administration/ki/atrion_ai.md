---
modul: atrion_ai
version: 20.0.1.4.1
quelle: f191fce9
description: "Die App KI: KI-Provider und ihre Schlüssel verwalten, Verwendungen festlegen und Kosten und Token-Verbrauch jedes Aufrufs sehen."
---

# KI

Hier legst du fest, welche KI atrion und seine Programme nutzen, und siehst, was sie kostet.

## Zweck

Programme wie der atrion Importer fragen eine KI um Rat, zum Beispiel wie ein Datensatz zu korrigieren ist, den atrion beim Import ablehnt. Welche KI das ist, entscheidest du an einer Stelle in atrion: Du erfasst die **Provider** (OpenAI, Anthropic, Azure Foundry oder einen Dienst mit der Schnittstelle von OpenAI), hinterlegst ihren Schlüssel und wählst je **Verwendung** Provider und Modell. Ob ein Provider Personendaten bekommen darf, hältst du beim Provider fest; erlaube es nur, wenn mit ihm ein Vertrag zur Auftragsbearbeitung besteht, denn er erhält dann Werte aus Datensätzen; Verwendungen, die Personendaten senden, lassen nur solche Provider zu.

Ein Programm schickt seine Frage an atrion (`ai.ask`). atrion fragt den Provider, gibt die Antwort zurück und zählt die Tokens; der Schlüssel verlässt den Server nie. Von sich aus fragt atrion eine KI nur für die Verwendungen **Dokumente erkennen** und **Scans und Fotos lesen** des [Eingangs](../../verwaltung/eingang/atrion_inbox.md), und nur, wenn du dafür einen Provider wählst, der Personendaten erhalten darf. So siehst du unter **Token-Verbrauch** an einem Ort, welcher Provider und welches Modell wie viel gebraucht hat, für welche Verwendung, von wem und aus welchem Programm. Zu jedem Aufruf siehst du auch, ob ein Fehler auftrat und wie lange er dauerte. Frage und Antwort speichert atrion nur, wenn das Programm es bei seiner Frage verlangt. Es entfernt dabei alles, was wie ein Schlüssel aussieht, kürzt lange Texte und löscht sie nach einer einstellbaren Frist; die Zahlen bleiben.

## Installation

Die App gehört zu jeder Installation von atrion, du installierst sie nicht einzeln. Bevor du den ersten Schlüssel hinterlegst, muss dein Hosting-Partner den Serverschlüssel für die Verschlüsselung der Schlüssel setzen; ohne ihn lässt atrion keinen Schlüssel speichern.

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

**Azure Foundry.** Wähle beim Provider die Schnittstelle **Azure Foundry** und füge als Adresse irgendeine Adresse deiner Ressource ein, auch die lange aus dem Azure-Portal; atrion erkennt die Ressource. Als Modell trägst du den Namen der Bereitstellung in Azure ein. Das geht mit allen Modellen der Ressource, zum Beispiel von OpenAI, Mistral oder Anthropic. Den Schlüssel setzt du mit **Schlüssel setzen**, danach prüfst du den Provider mit **Prüfen**.

**OCR-Modell.** Ein Modell, das Scans und Fotos liest, zum Beispiel Mistral Document AI, trägst du beim Provider unter **OCR-Modell** ein. Benutzt wird es, sobald du den Provider unter **KI › Verwendungen** für **Scans und Fotos lesen** wählst.

**Einen Provider prüfen.** Klicke beim Provider **Prüfen**. Der Reiter **Prüfen** sagt in einem Satz, was los ist und was du tust; darunter steht unter **Antwort des Providers**, was er selbst geschrieben hat, meist auf Englisch. Ersetzt oder entfernst du den Schlüssel, löscht atrion das Ergebnis der letzten Prüfung: Prüfe den Provider danach neu.

![Reiter Prüfen mit der Antwort des Providers](../../../assets/screenshots/atrion_ai/01-pruefen.png)

| Meldung | Was du tust |
|---|---|
| «Der Provider lehnt den Schlüssel ab.» | Setze mit **Schlüssel ersetzen** einen gültigen. Ist noch keiner hinterlegt, heisst der Knopf **Schlüssel setzen**. |
| «Der Provider ist nicht erreichbar.» oder «Der Provider liefert keine Liste seiner Modelle.» | Prüfe die Adresse. |
| «Die Adresse führt ins lokale Netz.» | Gib die öffentliche Adresse des Providers ein. |
| «Der Provider leitet atrion an eine andere Adresse weiter.» | Gib diese Adresse ein. |
| «Der Provider antwortet nicht rechtzeitig.», «… nimmt im Moment keine weiteren Anfragen an.» oder «… hat eine Störung.» | Versuche es später noch einmal. |

**Freigabe für Personendaten.** **Darf Personendaten bekommen** gilt für die Adresse, für die du sie erteilt hast. Trägst du die Adresse eines anderen Servers oder eine andere Schnittstelle ein, warnt atrion: Beim Speichern endet die Freigabe, und die Verwendungen, die sie brauchen, werden ausgeschaltet. Auch der Schlüssel gilt nur für seinen Server. Erteile die Freigabe wieder, wenn für die neue Adresse ein Vertrag zur Auftragsbearbeitung besteht, und schalte die Verwendungen wieder ein.

![Warnung bei einer neuen Adresse](../../../assets/screenshots/atrion_ai/02-neue-adresse.png)

**Für alle passenden Verwendungen.** Mit **Für alle passenden Verwendungen verwenden** wählst du den Provider bei allen Verwendungen, die noch keinen haben und zu ihm passen. Die Meldung nennt, welche ihn jetzt nutzen und welche ausgelassen wurden, je mit dem Grund. Eine Verwendung mit Personendaten wird ausgelassen, solange der Provider keine erhalten darf.

![Meldung nach Für alle passenden Verwendungen verwenden](../../../assets/screenshots/atrion_ai/03-passende-verwendungen.png)

Im **Token-Verbrauch** gruppierst du nach Provider, Modell, Verwendung, Benutzer:in, Quelle, Status oder Monat; die Liste zeigt die Summe der Kosten in CHF. Eingabe- und Ausgabe-Tokens und den Preis des Providers blendest du als Spalten ein. Mit dem Filter **Fehler** findest du die Aufrufe, bei denen der Provider nicht geantwortet hat. Ein Klick auf einen Aufruf öffnet seine Einzelheiten mit den Reitern **Fehler**, **Anfrage** und **Antwort**. Beim Provider und bei der Verwendung führt die Schaltfläche **Token-Verbrauch** direkt zu deren Aufrufen.

Unter **KI › Verwendungen** wählst du das **Modell** aus der Liste des Providers, sobald seine Prüfung die Modelle gelesen hat; die Liste zeigt nur Modelle der passenden Art. Ein Modell, das die Liste nicht zeigt, trägst du unter **Anderes Modell** ein. Ohne Liste ist das Modell ein freies Feld. Lässt du es leer, zeigt atrion als Platzhalter das Modell, das stattdessen gilt, zum Beispiel «(vom Provider)». Die Spalte **Verwendetes Modell** zeigt, welches Modell tatsächlich genommen wird. Bietet der Provider das gewählte Modell nicht an, ist die Verwendung nicht bereit, mit dem Grund **Modell vom Provider nicht angeboten**.

Bei jeder Verwendung legst du fest, wie viel sie pro Tag höchstens braucht, für Programme und für atrion selbst: **Aufrufe pro Tag** (Standard 1000; 0 heisst keine Aufrufe) und **Token pro Tag** (Standard 20 Millionen), bei **Scans und Fotos lesen** stattdessen **Seiten pro Tag** (Standard 2000). Bei Token und Seiten heisst 0 keine Grenze. Es gilt der Tag in der Schweiz; ist eine Grenze erreicht, fragt atrion erst am nächsten Tag wieder. Fragt atrion selbst, steht der Aufruf im **Token-Verbrauch** mit Token und Dauer, ohne Frage und Antwort.

Ist eine Verwendung nicht bereit, nennt die Spalte **Warum nicht bereit** unter **KI › Verwendungen** den Grund; du blendest sie mit dem Symbol rechts im Kopf der Liste ein. Beim Provider unterscheidet atrion vier Fälle:

| Grund | Was los ist | Was du tust |
|---|---|---|
| **Provider lehnt seinen Schlüssel ab** | Der Provider antwortet, nimmt den Schlüssel aber nicht an, zum Beispiel weil er abgelaufen ist. Der Provider steht auf **Schlüssel abgelehnt**. | Unter **KI › Provider** einen neuen Schlüssel setzen und den Provider prüfen. |
| **Kein Schlüssel** | Beim Provider ist kein Schlüssel hinterlegt. | Unter **KI › Provider** einen Schlüssel setzen und den Provider prüfen. |
| **Provider noch nicht geprüft** | Der Provider wurde noch nie geprüft, oder seine Adresse oder sein Schlüssel hat seither geändert. | Unter **KI › Provider** den Provider prüfen. |
| **Provider nicht erreichbar** | atrion erreicht den Provider nicht. | Unter **KI › Provider** die Adresse des Providers prüfen. |

Hat eine Verwendung keinen eigenen Provider und funktioniert keiner, zeigt sie den Grund des ersten aktiven Providers, der ihre Daten bekommen darf. **Kein Provider** heisst, dass kein Provider aktiv ist. Ein Programm wie der atrion Importer bekommt für eine Verwendung, die nicht bereit ist, statt einer Antwort den Grund und einen Satz, was in atrion zu tun ist, in seiner Sprache. Wo atrion selbst fragt, gilt nur der Provider, den du für diese Verwendung gewählt hast: Ohne ihn zeigt sie **Kein Provider**, auch wenn andere Provider aktiv sind.

## Einstellungen

Unter **Verwaltung › Einstellungen**, Kategorie **KI**, bestimmt **Tage, die Anfrage und Antwort aufbewahrt werden**, wie lange Frage und Antwort bleiben, wenn ein Programm sie aufbewahren will (Standard 30); danach bleiben nur die Zahlen. Mit **Token-Verbrauch: nur Zahlen** speichert atrion sie nie, nur Token, Dauer und Status. Den **Zuschlag auf KI-Kosten in Prozent** schlägt atrion bei neuen Preisen vor. Alle Einstellungen: [Einstellungen](../../verwaltung/atrion_settings.md).

## Rechte

Die App gehört zu **atrion Administrator**. Nur diese Personen sehen sie, erfassen Provider, setzen Schlüssel, wählen Verwendungen und sehen den Token-Verbrauch und die Kosten. Sie erfassen auch die Preise mit dem Zuschlag und schliessen die Monate ab. Ein Programm, das KI nutzt, braucht einen API-Client, dessen Benutzer **atrion Administrator** ist und schreiben darf: damit stellt es seine Fragen über atrion. Den Schlüssel selbst gibt atrion nie heraus und zeigt ihn nie an, nur seine letzten vier Zeichen. Den Token-Verbrauch kann niemand ändern oder löschen; nur atrion leert Anfrage, Antwort und Fehler nach der eingestellten Frist. Über die Schnittstellen (REST, MCP) gibt atrion nur Zahlen, Kosten, Status, Dauer und Datensatz heraus, nie die Texte.
