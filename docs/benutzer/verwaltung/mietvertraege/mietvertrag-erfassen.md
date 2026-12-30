---
description: "Einen Mietvertrag mit dem Assistenten in atrion erfassen: Objekte, Mietpartei, Konditionen, Mietzins und Kaution in einem Durchgang."
---

# Mietvertrag erfassen

Der Assistent führt dich durch alles, was ein Mietvertrag braucht, auch wenn ein Einstellplatz oder ein Bastelraum dazugehört.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**, bei den Mandaten, die sie sehen.

## Schritte

1. Öffne **Verwaltung › Mietverträge › Mietvertrag erfassen**, oder klicke am Objekt auf **Mietvertrag erfassen**. Wähle den Mietbeginn und das Objekt. Einstellplätze und Nebenräume wählst du unter **Mit diesen Objekten**: Jedes Objekt erhält einen eigenen Vertrag, verknüpft mit dem Hauptvertrag. Mit **Weiter** kommst du zum nächsten Schritt.

    ![Objekte wählen](../../../assets/screenshots/mietvertrag-erfassen/01-objekte.png)

2. Wähle eine **Bestehende Partei**, oder erfasse mit **Personen oder Firma** neue Mieterinnen und Mieter. Ab zwei Personen legt atrion die Gemeinschaft mit ihren Mitgliedern an.

    ![Mietpartei wählen](../../../assets/screenshots/mietvertrag-erfassen/02-mietpartei.png)

3. Prüfe Vertragsart, Befristung, Mindestdauer, Kündigungsfrist und Kündigungstermine. atrion schlägt sie vor. Bei einer **Familienwohnung** setzt du den Haken.

    ![Konditionen prüfen](../../../assets/screenshots/mietvertrag-erfassen/03-konditionen.png)

4. Prüfe den Mietzins je Objekt; atrion schlägt den Soll-Mietzins vor. Nenne die Nebenkosten einzeln, akonto oder pauschal. Unter **Letzte brutto** steht zum Vergleich der letzte Mietzins.

    ![Mietzins und Nebenkosten](../../../assets/screenshots/mietvertrag-erfassen/04-mietzins.png)

5. Trage die Kaution ein, wenn ihr eine vereinbart habt. Die MWST-Option erscheint nur, wenn die Liegenschaft optiert ist.

    ![Kaution eintragen](../../../assets/screenshots/mietvertrag-erfassen/05-kaution.png)

6. Prüfe alles und klicke auf **Aktivieren**, oder auf **Als Entwurf speichern**, wenn noch etwas fehlt.

    ![Zusammenfassung vor dem Aktivieren](../../../assets/screenshots/mietvertrag-erfassen/06-zusammenfassung.png)

## Hinweise

- Ab dem Schritt **Objekte** ist der Vertrag als Entwurf gespeichert. Mit **Schliessen, Entwurf behalten** machst du später weiter: am Vertrag mit **Im Assistenten weiterfahren** oder am Objekt mit **Mietvertrag erfassen**. Mit **Entwurf verwerfen** löschst du ihn mit allem, was du eingegeben hast.
- Ein aktiver Vertrag ohne Mietzins zählt im Mieterspiegel mit null Franken. Die Zusammenfassung nennt solche Verträge, bevor du aktivierst.
- Fehlt beim Aktivieren etwas, zeigt atrion alles auf einmal. Verknüpfte Verträge werden zusammen aktiviert, alle oder keiner.
- Beim Aktivieren endet der Leerstand des Objekts am Tag vor dem Mietbeginn. Ist das Objekt schon vermietet, nennt atrion den bestehenden Vertrag.
- Die Nummer besteht aus der Nummer des Objekts und einer Laufnummer: **12/101-3** ist der dritte Vertrag des Objekts 12/101. Sie wird nie neu vergeben.
- Ab **Aktiv** sind Objekt, Vertragsart und Mietbeginn gesperrt. Du änderst sie mit **Stammdaten ändern** und nennst den Grund.
- Beim Aktivieren übernimmt der Vertrag Bezeichnung, Nebenräume und Mitbenützung [vom Objekt](../bestand/objekt-mietvertrag.md). Spätere Änderungen am Objekt ändern den Vertrag nicht, ausser du klickst auf **Erneut vom Objekt übernehmen**.
- Nach einem Verkauf der Liegenschaft läuft der Mietvertrag mit der neuen Eigentümerschaft weiter (Art. 261 OR). Der Vertrag behält die Vermieterschaft vom Mietbeginn; darunter steht **Vermieterschaft heute**, sobald es eine andere ist. [Dokumente](../dokumente/dokument-erzeugen.md) nennen die vom Tag, an dem du sie erstellst.
- Die Mieternummer aus dem bisherigen System steht unter **Bisherige Mieternummer**; du findest den Vertrag damit über die Suche.
- Einen Entwurf, den du selbst erfasst hast, verwirfst du im Assistenten. Jeden anderen entfernt ein atrion Administrator mit **Fehlerfassung löschen**.
- Über die Schnittstelle: `lease_capture`, `lease_create`, `lease_update` und `lease_activate`.
