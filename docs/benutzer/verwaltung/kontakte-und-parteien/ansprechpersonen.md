---
description: "Ansprechpersonen einer Firma in atrion: wer für die Firma arbeitet, mit Beruf, Telefon und E-Mail im Reiter Ansprechpersonen."
---

# Ansprechpersonen einer Firma

Bei einer Firma hältst du fest, wer für sie arbeitet und wen du anrufst, zum Beispiel die Bewirtschafterin der Pensionskasse oder den Hauswart einer Firma.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**.

## Schritte

1. Öffne die Firma unter **Verwaltung › Kontakte › Kontakte** und wähle den Reiter **Ansprechpersonen**. Er erscheint nur bei Firmen und zeigt jede Person mit Beruf, Telefon und E-Mail.

    ![Reiter Ansprechpersonen einer Firma](../../../assets/screenshots/ansprechpersonen/01-reiter.png)

2. Klicke **Ansprechperson hinzufügen**. atrion öffnet einen neuen Kontakt, der schon zur Firma gehört und ihre Sprache übernimmt. Trage Vorname und Nachname ein und im Reiter **Person** unter **Beruf**, was die Person in der Firma macht, zum Beispiel Buchhaltung. Speichere mit **Speichern**.

    ![Neue Ansprechperson mit Beruf](../../../assets/screenshots/ansprechpersonen/02-neue-person.png)

3. Zurück in der Firma steht die Person im Reiter **Ansprechpersonen**, ihr Beruf in der Spalte **Beruf**. Ein Klick auf den Namen öffnet sie.

    ![Die Ansprechperson in der Liste der Firma](../../../assets/screenshots/ansprechpersonen/03-liste.png)

## Hinweise

- Eine Ansprechperson ist ein eigener Kontakt mit Adresse, Telefon, E-Mail und Verlauf. Telefon und E-Mail pflegst du dort wie bei jedem Kontakt (siehe [Kontakt pflegen](kontakt-pflegen.md)).
- Eine archivierte Ansprechperson bleibt grau in der Liste, damit du siehst, wer früher zuständig war.
- Aktionäre und Eigentümer einer Firma werden hier nicht erfasst. Wem eine Liegenschaft gehört, steht in der Liegenschaft im Reiter **Eigentumsverhältnisse** (siehe [Portfolio](../bestand/index.md#eigentum)).
- Über die Schnittstelle legst du eine Ansprechperson mit `contact_create` und der Firma unter `company` an.
