---
description: "Dokumente im Eingang von atrion ablegen: hineinziehen, Vorschläge prüfen, Partei oder Objekt wählen und eine Ablage zurücknehmen."
---

# Dokumente ablegen

Zieh Dokumente in den Eingang. atrion liest sie und zeigt, wohin sie gehören. Was offen ist, wählst du.

## Wer darf das

Personen mit der Rolle **atrion Eingang: Ablegen**. Sie legen bei den Mandaten ab, die sie sehen.

## Schritte

1. Öffne **Eingang** und zieh die Dateien auf **Dokumente hierher ziehen**. Unter **Prüfen** steht, was auf dich wartet. Wähle ein Dokument: In der Mitte siehst du es mit den markierten Stellen, rechts die Angaben. Passen mehrere Objekte, wählst du eines mit einem Klick.

    ![Ein Rapport im Eingang mit zwei möglichen Objekten](../../../assets/screenshots/dokumente-ablegen/01-eingang.png)

2. Eine Partei bestätigst du immer selbst. Vergleiche den Namen im Dokument mit dem Vorschlag und klicke darauf.

    ![Die Partei einer Kündigung bestätigen](../../../assets/screenshots/dokumente-ablegen/02-partei-bestaetigen.png)

3. Ist alles da, steht **Bereit zum Ablegen**. Prüfe den Namen und klicke auf **Ablegen**. Das Dokument erhält eine Referenz und steht im Reiter **Dokumente** des Mandats, der Liegenschaft und des Objekts.

    ![Eine Kündigung ist bereit zum Ablegen](../../../assets/screenshots/dokumente-ablegen/03-bereit.png)

4. Unter **Abgelegt** siehst du die letzten Dokumente und ob atrion sie **Automatisch** abgelegt hat oder eine Person sie **Geprüft** hat. Ist etwas am falschen Ort, klicke auf **Zurücknehmen**. Das Dokument ist wieder im Eingang und behält seine Referenz.

    ![Ein automatisch abgelegtes Dokument](../../../assets/screenshots/dokumente-ablegen/04-abgelegt.png)

## Hinweise

- Geeignet sind PDF, Scans und Fotos in Deutsch, Französisch und Italienisch. Andere Dateien legst du ab, ohne dass atrion sie liest.
- Betrifft ein Dokument die ganze Liegenschaft statt eines Objekts, klicke beim Objekt auf den Vorschlag dafür.
- Steht im Dokument eine Referenz von atrion, zum Beispiel auf einem unterschriebenen Vertrag, bietet atrion **Neue Fassung von** an. Die Referenz bleibt, die früheren Fassungen auch.
- Kommt dieselbe Datei ein zweites Mal, weist atrion darauf hin.
- **Verwerfen** ist für Werbung und Irrläufer.
- Über die Schnittstelle: `inbox_entry_create`, `inbox_entry_update`, `inbox_entry_file` und `inbox_entry_take_back`.
