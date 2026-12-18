---
description: "In der App Datenqualität festlegen, welche Prüfungen laufen und wie oft, und eine Prüfung sofort laufen lassen."
---

# Prüfungen einstellen

Festlegen, welche Prüfungen atrion im Hintergrund laufen lässt und wie oft, und eine Prüfung sofort starten.

## Wer darf das

Personen mit der Rolle **atrion Administrator**. **atrion User** sehen die Prüfungen, ändern sie aber nicht.

## Schritte

1. Öffne **Datenqualität › Einstellungen › Prüfungen**. Die Tabelle zeigt jede Prüfung mit Kategorie, Quelle, Intervall, letztem Lauf und der Zahl der aktiven Befunde. Mit dem Schalter **Aktiv** schaltest du eine Prüfung direkt in der Tabelle ein oder aus.

    ![Öffne Datenqualität › Einstellungen › Prüfungen](../../assets/screenshots/pruefungen-einstellen/01-liste.png)

2. Klicke eine Prüfung an. Hier wählst du das **Intervall** (täglich, wöchentlich oder monatlich) und bei Prüfungen gegen einen Dienst wie ZEFIX oder das GWR die **Datensätze pro Lauf**. **Jetzt prüfen** startet die Prüfung sofort, **Aktive Befunde** öffnet ihre Befunde.

    ![Eine Prüfung mit Intervall und Jetzt prüfen](../../assets/screenshots/pruefungen-einstellen/02-pruefung.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1256545379?dnt=1&title=0&byline=0&portrait=0" title="Video: Prüfungen einstellen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- atrion schaut jede Stunde, welche Prüfungen fällig sind, und lässt sie laufen. Wann eine Prüfung das nächste Mal läuft, steht unter **Nächster Lauf**.
- Prüfungen gegen einen Dienst prüfen pro Lauf nur so viele Datensätze, wie unter **Datensätze pro Lauf** steht, und machen beim nächsten Lauf weiter.
- Ging ein Lauf schief, zum Beispiel weil ein Dienst nicht erreichbar war, steht der Fehler bei der Prüfung. Der Filter **Mit Fehler** zeigt alle solchen Prüfungen.
- Die Prüfungen gegen ZEFIX brauchen den Zugang zu ZEFIX in den Einstellungen und sind am Anfang ausgeschaltet. Welche Prüfung was findet, steht unter [Datenqualität](index.md).
