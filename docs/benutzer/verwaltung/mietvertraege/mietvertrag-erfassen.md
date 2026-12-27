---
description: "Einen Mietvertrag in atrion erfassen: Objekt, Mietpartei und Konditionen, dazu den Einstellplatz verknüpfen und beide aktivieren."
---

# Mietvertrag erfassen

Du wählst Objekt, Mietpartei und Mietbeginn; Vertragsart, Kündigungsfrist und Kündigungstermine schlägt atrion vor.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**, bei den Mandaten, die sie sehen.

## Schritte

1. Öffne **Verwaltung › Mietverträge › Mietverträge** und klicke auf **Neu**. Wähle das **Objekt**, die **Mietpartei** und den **Mietbeginn**. Ist der Vertrag befristet, setzt du **Befristet bis**. Speichere mit **Speichern**: Der Vertrag hat jetzt eine Nummer und ist ein Entwurf.

    ![Mietvertrag im Entwurf](../../../assets/screenshots/mietvertrag-erfassen/01-entwurf.png)

2. Prüfe im Reiter **Konditionen** die Kündigungsfrist, die Kündigungstermine und die Mindestdauer. Bei einer **Familienwohnung** setzt du den Haken.

    ![Konditionen eines Mietvertrags](../../../assets/screenshots/mietvertrag-erfassen/02-konditionen.png)

3. Gehört ein Einstellplatz oder Bastelraum dazu, erfasst du dafür einen eigenen Vertrag und wählst im Reiter **Objekt** unter **Hauptvertrag** den Vertrag der Wohnung.

    ![Vertrag eines Einstellplatzes mit seinem Hauptvertrag](../../../assets/screenshots/mietvertrag-erfassen/03-verknuepft.png)

4. Öffne den Vertrag der Wohnung und klicke auf **Aktivieren**. Verknüpfte Verträge werden mit aktiviert, alle oder keiner.

    ![Aktiver Mietvertrag mit verknüpftem Einstellplatz](../../../assets/screenshots/mietvertrag-erfassen/04-aktiv.png)

## Hinweise

- Fehlt beim Aktivieren etwas, zeigt atrion alles auf einmal.
- Beim Aktivieren endet der Leerstand des Objekts am Tag vor dem Mietbeginn. Ist das Objekt schon vermietet, nennt atrion den bestehenden Vertrag.
- Die Nummer besteht aus der Nummer des Objekts und einer Laufnummer: **12/101-3** ist der dritte Vertrag des Objekts 12/101. Sie wird nie neu vergeben.
- Ab **Aktiv** sind Objekt, Vertragsart und Mietbeginn gesperrt. Du änderst sie mit **Stammdaten ändern** und nennst den Grund.
- Beim Aktivieren übernimmt der Vertrag Bezeichnung, Nebenräume und Mitbenützung [vom Objekt](../bestand/objekt-mietvertrag.md). Spätere Änderungen am Objekt ändern den Vertrag nicht, ausser du klickst auf **Erneut vom Objekt übernehmen**.
- Die Mieternummer aus dem bisherigen System steht unter **Bisherige Mieternummer**; du findest den Vertrag damit über die Suche.
- Einen irrtümlich erfassten Entwurf entfernt ein atrion Administrator mit **Fehlerfassung löschen**.
- Über die Schnittstelle: `lease_create`, `lease_update` und `lease_activate`.
