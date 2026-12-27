---
description: "Dokumente im Eingang von atrion ablegen: hochladen, in der Liste Verarbeiten prüfen, neu erkennen, ablegen und zurücknehmen."
---

# Dokumente ablegen

Lade Dokumente im **Eingang** hoch. atrion liest sie. Unter **Verarbeiten** siehst du, was bereit ist und wo noch etwas fehlt.

## Wer darf das

Personen mit der Rolle **atrion Eingang: Ablegen**. Sie legen bei den Mandaten ab, die sie sehen.

## Schritte

1. Öffne **Eingang** und klicke auf **Hochladen**. Zieh die Dateien auf **Dokumente hierher ziehen** oder klicke darauf und wähle sie aus. Sind alle hochgeladen, schliesst sich das Fenster, und die Dokumente stehen in der Liste **Verarbeiten**.

    ![Dokumente im Eingang hochladen](../../../assets/screenshots/dokumente-ablegen/01-hochladen.png)

2. In der Liste **Verarbeiten** stehen alle Dokumente, die noch nicht abgelegt sind. Der **Status** sagt, wie weit sie sind. Wähle die Dokumente mit dem Status **Bereit** mit den Kästchen links aus und klicke auf **Ablegen**.

    ![Die Liste Verarbeiten mit dem Status je Dokument](../../../assets/screenshots/dokumente-ablegen/02-verarbeiten.png)

3. Fehlt etwas, klicke auf das Dokument. Links siehst du es mit den markierten Stellen, rechts die Angaben. Passen mehrere Objekte, wählst du eines mit einem Klick. Eine Partei bestätigst du immer selbst: Vergleiche den Namen im Dokument mit dem Vorschlag und klicke darauf.

    ![Die Partei einer Kündigung bestätigen](../../../assets/screenshots/dokumente-ablegen/03-partei-bestaetigen.png)

4. Ist alles da, steht **Bereit zum Ablegen**. Prüfe den Namen und klicke auf **Ablegen**. Das Dokument erhält eine Referenz und steht im Reiter **Dokumente** des Mandats, der Liegenschaft und des Objekts.

    ![Eine Kündigung ist bereit zum Ablegen](../../../assets/screenshots/dokumente-ablegen/04-bereit.png)

5. Ist etwas am falschen Ort, nimm in der Suche den Filter weg, öffne das abgelegte Dokument und klicke auf **Zurücknehmen**. Es ist wieder unter **Verarbeiten** und behält seine Referenz.

    ![Ein automatisch abgelegtes Dokument](../../../assets/screenshots/dokumente-ablegen/05-abgelegt.png)

## Der Status

| Status | Was er heisst |
|---|---|
| **In Arbeit** | atrion liest das Dokument noch oder wartet auf den KI-Provider. |
| **Prüfen** | Eine Angabe fehlt oder ist unsicher. Die Liste sagt, welche. |
| **Bereit** | Alles ist da und eindeutig. Du kannst es ablegen. |
| **Abgelegt** | Das Dokument ist beim Mandat. |

## Hinweise

- atrion merkt sich das Konto und die Kundennummer der Dokumente, die du ablegst. Das nächste Dokument mit derselben Nummer schlägt es beim selben Mandat vor.
- Hat atrion ein Dokument schlecht gelesen, klicke auf **Neu erkennen**, im Dokument oder in der Liste für mehrere auf einmal. atrion liest es dann gründlicher. Was du selbst eingetragen hast, bleibt.
- Wählst du in der Liste auch Dokumente aus, die nicht bereit sind, legt atrion nur die anderen ab und nennt die übrigen mit dem Grund.
- Geeignet sind PDF, Scans und Fotos in Deutsch, Französisch und Italienisch. Andere Dateien legst du ab, ohne dass atrion sie liest.
- Betrifft ein Dokument die ganze Liegenschaft statt eines Objekts, klicke beim Objekt auf den Vorschlag dafür.
- Steht im Dokument eine Referenz von atrion, zum Beispiel auf einem unterschriebenen Vertrag, bietet atrion **Neue Fassung von** an. Die Referenz bleibt, die früheren Fassungen auch.
- Kommt dieselbe Datei ein zweites Mal, weist atrion darauf hin.
- **Verwerfen** ist für Werbung und Irrläufer.
- Über die Schnittstelle: `inbox_entry_create`, `inbox_entry_update`, `inbox_entry_file` und `inbox_entry_take_back`.
