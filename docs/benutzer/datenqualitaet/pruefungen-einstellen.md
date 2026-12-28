---
description: "In der App Datenqualität festlegen, welche Prüfungen laufen und wie oft, und eine oder mehrere Prüfungen sofort laufen lassen."
---

# Prüfungen einstellen

Festlegen, welche Prüfungen atrion im Hintergrund laufen lässt und wie oft, und Prüfungen sofort starten.

## Wer darf das

Personen mit der Rolle **atrion Administrator**. Andere sehen den Menüpunkt nicht.

## Schritte

1. Öffne **Datenqualität › Konfiguration › Prüfungen**. Die Tabelle zeigt jede Prüfung mit Kategorie, Quelle, Intervall, letztem Lauf und der Zahl der aktiven Befunde. Mit dem Schalter **Aktiv** schaltest du eine Prüfung direkt in der Tabelle ein oder aus.

    ![Öffne Datenqualität › Konfiguration › Prüfungen](../../assets/screenshots/pruefungen-einstellen/01-liste.png)

2. Um Prüfungen sofort laufen zu lassen, wähle sie mit den Kästchen links aus und klicke oben **Jetzt prüfen**. Sie laufen im Hintergrund, auch ausgeschaltete; ihre Befunde erscheinen, sobald sie fertig sind.

    ![Wähle Prüfungen aus und klicke Jetzt prüfen](../../assets/screenshots/pruefungen-einstellen/02-auswahl.png)

3. Klicke eine Prüfung an. Hier wählst du das **Intervall** (täglich, wöchentlich oder monatlich) und bei Prüfungen, die ein Register online abfragen (ZEFIX, UID-Register, GWR), die **Datensätze pro Lauf**, 1 bis 1000. **Jetzt prüfen** startet diese eine Prüfung: Fragt sie ein Register online ab, läuft sie im Hintergrund, sonst wartet die Seite, bis sie fertig ist. **Aktive Befunde** öffnet ihre Befunde.

    ![Eine Prüfung mit Intervall und Jetzt prüfen](../../assets/screenshots/pruefungen-einstellen/03-pruefung.png)

## Hinweise

- atrion schaut jede Stunde, welche Prüfungen fällig sind, und lässt sie laufen. Wann eine Prüfung das nächste Mal läuft, steht unter **Nächster Lauf**.
- Prüfungen, die ein Register online abfragen, laufen immer im Hintergrund und in Teilen: Nach so vielen Datensätzen, wie unter **Datensätze pro Lauf** steht, speichert atrion die Befunde und macht weiter, solange Zeit ist. Den Rest prüft der nächste Lauf.
- Ging ein Lauf schief, zum Beispiel weil ein Dienst nicht erreichbar war, steht der Fehler bei der Prüfung. Der Filter **Mit Fehler** zeigt alle solchen Prüfungen.
- Dasselbe geht über REST und MCP: `quality_check_update` ändert **Aktiv**, Intervall und Datensätze pro Lauf, `quality_check_run` startet eine Prüfung.
- **Postadressen** braucht das Strassenverzeichnis der Post. Solange es nicht geladen ist, prüft sie nichts und zeigt einen Fehler, statt jede Adresse als unbekannt zu melden; siehe [Ortschaften und Gemeinden](../stammdaten/l10n_ch_locality.md#einstellungen).
- Die Prüfungen gegen ZEFIX brauchen den Zugang zu ZEFIX in den Einstellungen und sind am Anfang ausgeschaltet. Welche Prüfung was findet, steht unter [Datenqualität](index.md).
