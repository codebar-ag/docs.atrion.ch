---
description: "Externe Nummern eines Objekts in atrion: Nummern der Ablesefirma, für Strom, Gas, Wasser und die Glasfaserdose (OTO), mit Anbieter und Gültigkeit."
---

# Externe Nummern eines Objekts

Unter **Externe Nummern** im Reiter **Schlüssel und Nummern** eines Objekts führst du die Nummern, die andere dem Objekt geben, zum Beispiel die Ablesefirma, das Elektrizitätswerk oder die Glasfaserdose (OTO-ID).

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**.

## Schritte

1. Öffne das Objekt unter **Verwaltung › Portfolio › Objekte** und wähle den Reiter **Schlüssel und Nummern**. Unten stehen die **Externe Nummern**.

    ![Externe Nummern eines Objekts](../../../assets/screenshots/externe-nummern/01-reiter.png)

2. Klicke **Zeile hinzufügen**. Wähle unter **Anbieter**, wer die Nummer vergeben hat, dann die **Art** (Ablesung, Strom, Gas, Wasser oder Glasfaser (OTO)), trage die **Nummer** und das Datum **Ab** ein. Speichere mit **Speichern**.

    ![Eine neue externe Nummer](../../../assets/screenshots/externe-nummern/02-zeile.png)

## Hinweise

- Eine neue Nummer derselben Art beendet die bisherige am Vortag, zum Beispiel beim Wechsel der Ablesefirma. Die alte Nummer bleibt grau in der Liste, so bleibt der Verlauf erhalten.
- Der **Anbieter** ist eine Partei, zum Beispiel die Ablesefirma als Firma in den Kontakten.
- **Bis** darf nicht vor **Ab** liegen. Ist **Bis** leer, gilt die Nummer.
- Über die Schnittstelle: `unit_update` mit `external_numbers`. Einträge mit `id` ändern eine Nummer, Einträge ohne `id` kommen dazu; die Schnittstelle löscht keine Nummer.
