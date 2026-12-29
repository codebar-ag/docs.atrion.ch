---
description: "Den Mietzins eines Mietvertrags in atrion führen: Nettomiete, Nebenkosten einzeln, Fälligkeit und Staffelmiete, heute und im Voraus."
---

# Mietzins

atrion weiss für jeden Tag, welcher Mietzins gilt und woraus er besteht.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**, bei den Mandaten, die sie sehen.

## Schritte

1. Öffne den Mietvertrag und den Reiter **Mietzins**. Du siehst alle früheren, heutigen und künftigen Mietzinse mit Nettomiete, Bruttomiete und Status.

    ![Reiter Mietzins im Mietvertrag](../../../assets/screenshots/mietzins/01-reiter.png)

2. Klicke auf **Neuer Mietzins**, prüfe **Gültig ab** (vorgeschlagen ist der Erste des nächsten Monats) und trage die Beträge pro Monat ein. Darunter nennst du jede Position der Nebenkosten einzeln, zum Beispiel Heizung, Warmwasser oder Hauswartung, je **Akonto** oder **Pauschal**. Der bisherige Mietzins endet am Tag davor.

    ![Neuer Mietzins mit Nebenkosten](../../../assets/screenshots/mietzins/02-neuer-mietzins.png)

3. Prüfe den Mietzins und klicke in der Zeile auf das Häkchen **Definitiv setzen**.

    ![Definitiver Mietzins](../../../assets/screenshots/mietzins/03-definitiv.png)

## Hinweise

- Alle Mietzinse deiner Mandate stehen unter **Verwaltung › Mietverträge › Vertragsmietzinse**, auf Wunsch nur die provisorischen.
- Definitiv geht erst, wenn jede Position der Nebenkosten einzeln genannt ist. Was der Vertrag nicht einzeln nennt, darfst du nicht separat verrechnen.
- Einen Mietzins korrigierst du mit dem Stift **Korrigieren** in der Zeile und einer Notiz, warum. Die Notiz ist immer nötig, auch bei einem provisorischen Mietzins und über die Schnittstelle (`note`).
- Das Ende, die Nebenkosten, die Fälligkeit und die Differenz zum Soll-Mietzins blendest du mit dem Symbol rechts im Kopf der Liste ein.
- Künftige Mietzinse erfasst du im Voraus, zum Beispiel für eine Staffelmiete. Sie gilt nur, wenn der Vertrag mindestens drei Jahre dauert und der Mietzins höchstens einmal im Jahr steigt (Art. 269c OR). atrion warnt, wenn etwas davon fehlt.
- Eine Erhöhung in atrion zu erfassen, ersetzt das amtliche Formular nicht.
- Weicht der Mietzins vom [Soll-Mietzins](../bestand/soll-mietzins.md) des Objekts ab, zeigt atrion die Differenz.
- Über die Schnittstelle: `rent_create`, `rent_set_definitive` und `rent_correct`.
