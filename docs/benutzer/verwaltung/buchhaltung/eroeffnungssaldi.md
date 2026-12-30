---
description: "Eröffnungssaldi in atrion erfassen: was Mietparteien und Eigentümer am Stichtag schulden oder zu viel bezahlt haben, und wie du korrigierst."
---

# Eröffnungssaldi

Du übernimmst die offenen Beträge der Mietparteien und Eigentümer eines Mandats aus der bisherigen Buchhaltung.

!!! note "atrion stellt noch keine Mietzinse in Rechnung"

    Die Saldi bleiben, wie du sie übernommen hast, bis jemand darauf bucht. Ein Eröffnungssaldo zeigt also den Stand am Stichtag, nicht den von heute.

## Wer darf das

Personen mit dem Recht **Buchhalter** in der Buchhaltung, bei den Mandaten, die sie sehen.

## Schritte

1. Öffne **Buchhaltung › Transaktionen › Eröffnungssaldi**. Die Liste zeigt je Mandat die Buchung mit ihrem Datum und, falls sie storniert ist, wodurch. Klicke auf **Eröffnungssaldi erfassen**.

    ![Liste der Eröffnungssaldi](../../../assets/screenshots/eroeffnungssaldi/01-liste.png)

2. Wähle das Mandat und den **Stichtag**: Die Saldi gelten am Ende dieses Tages. Erfasse je Konto eine Zeile mit Kontakt, Liegenschaft und **Saldo**. Gehört der Saldo zu genau einem Mietvertrag oder zu genau einem Stockwerkeigentum, wählst du es dazu. Unter **Bisheriges Konto** steht die Nummer aus der bisherigen Buchhaltung.

    ![Eröffnungssaldi erfassen](../../../assets/screenshots/eroeffnungssaldi/02-erfassen.png)

3. Vergleiche die Summe unter der Liste mit der bisherigen Buchhaltung und klicke auf **Eröffnungssaldi erfassen**. atrion verbucht alle Zeilen in einer Buchung und öffnet sie.

    ![Buchung mit den Eröffnungssaldi](../../../assets/screenshots/eroeffnungssaldi/03-buchung.png)

## Falsche Saldi korrigieren

Eine verbuchte Übernahme änderst du nicht. Du stornierst sie und erfasst die Saldi neu.

1. Öffne die Buchung, klicke auf **Eröffnungssaldi stornieren** und nenne den Grund. Beide Buchungen bleiben stehen. Was schon mit den Saldi ausgeglichen war, ist wieder offen.

    ![Eröffnungssaldi stornieren](../../../assets/screenshots/eroeffnungssaldi/04-stornieren.png)

2. Klicke in der Liste auf **Eröffnungssaldi erfassen** und wähle das Mandat: Die bisherigen Zeilen stehen wieder da. Korrigiere, was falsch war, und erfasse sie.

## Hinweise

- Ein positiver Saldo heisst: Der Kontakt schuldet den Betrag. Ein negativer heisst: Er hat zu viel bezahlt. Null geht nicht.
- Alle Saldi stehen auf dem Konto **1100**, auch die Guthaben. Die Gegenbuchung steht auf dem Konto der nicht verteilten Gewinne.
- Jedes Mandat hat höchstens eine gültige Übernahme. Gibt es schon eine, nennt atrion ihre Buchung.
- Die Liegenschaft gehört zum Mandat. Der Kontakt ist oder war Mietpartei des gewählten Mietvertrags oder Eigentümer des gewählten Objekts.
- Ist die Buchhaltung des Mandats am Stichtag schon abgeschlossen, lehnt atrion ab. Eine Stornierung liegt nie vor dem Tag der Buchung.
- Stimmt etwas nicht, nennt atrion die Fehler zusammen und verbucht nichts.
- Über die Schnittstelle: `opening_balance_create`, auf Wunsch mit einer Kontrollsumme (`total`) und nur zur Prüfung (`dry_run`), und `opening_balance_reverse`.
