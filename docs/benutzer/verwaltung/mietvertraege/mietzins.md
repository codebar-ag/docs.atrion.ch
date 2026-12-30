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
- Nennt der Vertrag nur eine einzige Pauschale für alles, ohne die Kosten aufzuzählen, wählst du die Position **Sämtliche Nebenkosten**, immer **Pauschal**. Daneben steht keine zweite Pauschale; so lässt sich auch dieser Mietzins definitiv setzen.
- Nennt der Vertrag für jede Pauschale einen eigenen Betrag, trägst du ihn unter **Betrag pro Monat** bei der Position ein: bei allen Pauschalen oder bei keiner. Zusammen ergeben die Beträge die Pauschale im Mietzins, sonst lehnt atrion ab.
- Ein neuer Mietzins übernimmt die Pauschalen des bisherigen. Bleibt ihre Summe gleich, bleiben auch die Beträge der einzelnen Positionen. Ist die Summe anders, übernimmt atrion nur die Namen, und du trägst die Beträge neu ein, wenn der Vertrag sie nennt. Hat der neue Mietzins keine Pauschale, fallen sie weg. Dasselbe gilt für `rent_create`.
- **Kehricht** und **Abwasser** sind zwei Positionen. Nennt der Vertrag beides, wählst du beide.
- Einen **Persönlichen Rabatt** hast du nur mit dieser Mietpartei vereinbart. Du trägst ihn als eigenen Bestandteil der Miete ein, ohne Ende. Er senkt die Nettomiete; daneben steht die **Nettomiete vor dem persönlichen Rabatt**. Übernimmt eine [andere Mietpartei](mietpartei.md) den Vertrag, endet er von selbst am Vortag, auch in den Mietzinsen, die du im Voraus erfasst hast. Beim Soll-Mietzins des Objekts gibt es ihn nicht.
- Einen Mietzins korrigierst du mit dem Stift **Korrigieren** in der Zeile und einer Notiz, warum. Die Notiz ist immer nötig, auch bei einem provisorischen Mietzins und über die Schnittstelle (`note`).
- Das Ende, die Nebenkosten, die Fälligkeit und die Differenz zum Soll-Mietzins blendest du mit dem Symbol rechts im Kopf der Liste ein.
- Künftige Mietzinse erfasst du im Voraus, zum Beispiel für eine Staffelmiete. Sie gilt nur, wenn der Vertrag mindestens drei Jahre dauert und der Mietzins höchstens einmal im Jahr steigt (Art. 269c OR). atrion warnt, wenn etwas davon fehlt.
- Eine Erhöhung in atrion zu erfassen, ersetzt das amtliche Formular nicht.
- Weicht der Mietzins vom [Soll-Mietzins](../bestand/soll-mietzins.md) des Objekts ab, zeigt atrion die Differenz.
- Über die Schnittstelle: `rent_create`, `rent_set_definitive` und `rent_correct`.
