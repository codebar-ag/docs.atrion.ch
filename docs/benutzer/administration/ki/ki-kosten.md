---
description: "KI-Kosten in atrion ansehen: Übersicht des Jahres, Preis des Providers und Zuschlag, und der Beleg für jeden Monat."
---

# KI-Kosten ansehen

atrion zeigt, was die KI kostet: den Preis des Providers, den Zuschlag und das Total, für das Jahr, einen Monat oder jeden einzelnen Aufruf.

## Wer darf das

Personen mit der Rolle **atrion Administrator** sehen Kosten, Preise und Monatsbelege, erfassen Preise, berechnen fehlende Kosten und schliessen Monate ab. Administratorrechte in Odoo allein genügen nicht.

## Schritte

1. Öffne **KI › Übersicht**. Oben stehen die Kosten des Jahres, darunter der Preis des Providers und der Zuschlag. Klicke im Diagramm auf einen Monat, um seine Tage zu sehen. Mit der Suche filterst du nach **Zeitraum**, **Verwendung** oder **Person** und gruppierst nach Verwendung, Modell, Person, Provider oder Quelle. Ein Klick auf eine Zeile öffnet die Aufrufe dahinter.

    ![Die Übersicht der KI-Kosten eines Jahres](../../../assets/screenshots/ki-kosten/01-uebersicht.png)

2. Öffne **KI › Preise** und wähle ein Modell. Links steht der **Preis des Providers je 1 Million Token** in seiner Währung, rechts, was mit **Kurs zu CHF** und **Zuschlag (%)** verrechnet wird. Einen neuen Preis erfasst du mit **Neu**: Provider, Modell genau wie im **Token-Verbrauch**, **Gültig ab**, Währung, Kurs, Zuschlag und Preise. Für ein Modell, das Dokumente liest, gilt der Preis für **1000 Seiten**.

    ![Ein Preis mit Kurs und Zuschlag](../../../assets/screenshots/ki-kosten/02-preis.png)

3. Öffne **KI › Monatsbelege** und wähle einen Monat. Der Beleg zeigt je Verwendung und Modell die Aufrufe, den Preis des Providers, den Zuschlag und den Betrag. Mit **PDF** oder **Excel** lädst du ihn herunter; das Excel enthält auch jeden einzelnen Aufruf. Einen vergangenen Monat schliesst du in der Liste mit **Monat abschliessen** ab.

    ![Der Beleg eines Monats](../../../assets/screenshots/ki-kosten/03-monatsbeleg.png)

## Hinweise

- Die Kosten eines Aufrufs stehen fest, sobald er gemacht ist: mit Preis, Kurs und Zuschlag seines Tages. Ein neuer Preis gilt erst ab seinem Tag.
- Ein Preis, mit dem schon gerechnet wurde, ist gesperrt. Für einen anderen Preis, Kurs oder Zuschlag erfasst du einen neuen mit eigenem **Gültig ab**, am schnellsten über **Duplizieren**.
- Nach der Installation ist die Preisliste leer. Fehlt der Preis eines Modells, sagt es die Übersicht, und seine Aufrufe sind nicht in den Kosten. Erfasse den Preis mit passendem **Gültig ab** und klicke auf **Fehlende Kosten berechnen**.
- Den Zuschlag unter **Verwaltung › Einstellungen** schlägt atrion bei neuen Preisen vor. Jeder Preis kann einen eigenen haben.
- Haben die Aufrufe einer Zeile verschiedene Zuschläge, zeigt sie den Durchschnitt.
- Ein abgeschlossener Monat ändert sich nicht mehr. Abschliessen geht erst, wenn jeder Aufruf einen Preis hat. Ein Aufruf, der erst danach protokolliert wird, zählt im nächsten offenen Monat.
- Die Beträge sind ohne MWST. atrion rechnet mit den Preisen, die du erfasst; mit der Rechnung des Providers vergleicht es nicht.
