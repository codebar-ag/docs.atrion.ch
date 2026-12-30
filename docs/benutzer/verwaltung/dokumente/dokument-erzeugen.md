---
description: "Ein Dokument in atrion erzeugen: Vorlage wählen, PDF mit Briefkopf ansehen und mit Referenz ablegen, später die unterschriebene Fassung dazu."
---

# Dokument erzeugen

atrion füllt eine Vorlage mit den Angaben des Datensatzes und legt das PDF mit dem Briefkopf der Verwaltung ab.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**, bei den Mandaten, die sie sehen.

## Schritte

1. Klicke im Reiter **Dokumente** auf **Erzeugen** und wähle die **Vorlage**. Bei einer Partei wählst du auch das Mandat, dessen Briefkopf gilt.

    ![Vorlage wählen](../../../assets/screenshots/dokument-erzeugen/01-vorlage.png)

2. **Vorschau** zeigt das fertige PDF. Fehlt eine Angabe, steht sie über der Vorschau; ohne sie entsteht kein Dokument.

    ![Vorschau des Dokuments](../../../assets/screenshots/dokument-erzeugen/02-vorschau.png)

3. **Erzeugen und ablegen** legt das PDF ab. Die Referenz steht auch auf der Seite. Kommt das Dokument unterschrieben zurück, legst du den Scan mit **Unterschriebene Fassung hinzufügen** dazu.

    ![Das abgelegte Dokument](../../../assets/screenshots/dokument-erzeugen/03-abgelegt.png)

## Hinweise

- Ein erzeugtes Dokument ändert sich nie, auch wenn du die Vorlage oder die Stammdaten später änderst.
- Zur Wahl stehen nur Vorlagen, die freigegeben sind (siehe [Dokumentvorlagen](dokumentvorlagen.md)).
- Ein Brief geht an die Korrespondenzadresse der Partei, sonst an die Hauptadresse. Geht die Post an eine Vertretung, steht «c/o» im Adressfenster.
- Als Vermieterschaft steht im Dokument, wem die Liegenschaft am **Datum** des Dokuments gehört, nicht wem sie beim Mietbeginn gehörte. Nach einem Verkauf nennt ein Brief zum selben Mietvertrag also die neue Eigentümerschaft, ab ihrem ersten Tag. Die Vorschau zeigt dasselbe.
- Die PDFs sind im Archivformat PDF/A.
- Über die Schnittstelle: `document_generate` und `document_add_signed`.
