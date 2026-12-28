---
description: "Dokumente in atrion hinzufügen: Dateien am Mandat, an der Liegenschaft, am Objekt oder an der Partei mit ihrer Dokumentart ablegen."
---

# Dokumente hinzufügen

Du legst eine Datei dort ab, wohin sie gehört. atrion gibt ihr eine Referenz und legt sie in den Ordner der Liegenschaft oder des Mandats.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**, bei den Mandaten, die sie sehen.

## Schritte

1. Öffne das Mandat, die Liegenschaft, das Gebäude, das Objekt oder die Partei und wähle den Reiter **Dokumente**. Klicke auf **Hinzufügen** oder zieh die Dateien auf den Reiter. Wähle die **Dokumentart** und klicke auf **Hinzufügen**.

    ![Ein Dokument hinzufügen](../../../assets/screenshots/dokumente-hinzufuegen/01-hinzufuegen.png)

2. Das Dokument steht im Reiter, mit seiner Art und seiner Referenz. Die Zahl im Reiter zählt alle Dokumente.

    ![Reiter Dokumente](../../../assets/screenshots/dokumente-hinzufuegen/02-reiter.png)

## Hinweise

- Auch Anhänge in den Nachrichten eines Datensatzes legt atrion ab.
- Eine neue Fassung behält die Referenz; die früheren Fassungen bleiben erhalten.
- Dokumente werden archiviert. Löschen geht erst, wenn die Aufbewahrung abgelaufen ist; ihre Dauer hängt von der Dokumentart und vom Mandat ab.
- Eine Datei darf höchstens so gross sein, wie es unter [Einstellungen](../atrion_settings.md) steht, ab Installation 50 MB.
- Über die Schnittstelle: `document_create`, `document_update` und `document_archive`.
