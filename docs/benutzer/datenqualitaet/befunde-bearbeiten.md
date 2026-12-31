---
description: "In der App Datenqualität die Befunde der Prüfungen ansehen, einen Vorschlag übernehmen oder einen Befund verwerfen."
---

# Befunde bearbeiten

Ansehen, was die Prüfungen gefunden haben, und jeden Befund erledigen: den Datensatz korrigieren, den Vorschlag übernehmen oder den Befund verwerfen.

## Wer darf das

Personen mit der Rolle **atrion User**. Sie sehen die Befunde der Mandate, die sie sehen dürfen, und die Befunde ohne Mandat, zum Beispiel zu einem Kontakt.

## Schritte

1. Öffne **Datenqualität › Befunde**. Die Liste zeigt die aktiven Befunde, gruppiert nach Kategorie. Klappe eine Kategorie auf.

    ![Öffne Datenqualität › Befunde und klappe eine Kategorie auf](../../assets/screenshots/befunde-bearbeiten/01-liste.png)

2. Klicke einen Befund an. Er zeigt die Prüfung, das Problem, den Datensatz, den aktuellen Wert und, wenn es einen gibt, den **Vorschlag**. Mit **Zum Datensatz** öffnest du den Datensatz und korrigierst ihn. Mit **Übernehmen** setzt atrion den Vorschlag ein. Trifft der Befund nicht zu, klickst du **Verwerfen**.

    ![Ein Befund mit Zum Datensatz, Übernehmen und Verwerfen](../../assets/screenshots/befunde-bearbeiten/02-befund.png)

## Hinweise

- Die Spalte **Nächster Schritt** sagt, was zu tun ist. **Übernehmbar**: atrion hat genau einen sicheren Vorschlag, **Übernehmen** genügt. **Auswahl nötig**: Mehrere Treffer kommen in Frage; mit **Auswählen** siehst du sie mit ihrer Übereinstimmung und wählst den richtigen. **Von Hand ergänzen**: Es gibt keinen Vorschlag, du korrigierst den Datensatz selbst. Danach kannst du filtern und gruppieren.
- Findet ein späterer Lauf das Problem nicht mehr, ist der Befund **Erledigt**. Kommt es wieder, ist er wieder aktiv.
- Ein verworfener Befund bleibt verworfen, solange die Prüfung dasselbe findet. Ändern sich die Angaben, ist er wieder aktiv; ist das Problem behoben, ist er **Erledigt**. Mit **Reaktivieren** holst du ihn zurück.
- **Übernehmen** gibt es nur, wo die Prüfung einen Vorschlag hat, zum Beispiel die Schreibweise der Post, eine UID aus ZEFIX oder eine EGID aus dem GWR. atrion übernimmt ihn mit derselben Funktion, die du auch von Hand ausführen würdest, und hält die Änderung im Verlauf fest.
- Zu einer unbekannten Strasse nennt der Befund die ähnlichsten der Postleitzahl; liegt eine Strasse gleichen Namens unter einer anderen Postleitzahl desselben Orts, steht sie zuoberst. Zu einer gelöschten Firma nennt er die Firma, die sie übernommen hat, wenn ZEFIX eine kennt.
- Konten der Mandate bestätigst du mit **Konten bestätigen**, im Befund oder oben in der Liste für mehrere gewählte Befunde. Der Filter **Konto nicht bestätigt** zeigt sie alle, siehe [Bankkonten der Mandate bestätigen](index.md#bankkonten-der-mandate-bestatigen).
- Mehrere Befunde erledigst du auf einmal: Wähle sie in der Liste mit den Kästchen links aus und klicke oben **Übernehmen** oder **Verwerfen**. atrion meldet, wie viele es übernommen oder verworfen hat; Befunde ohne Vorschlag bleiben offen.
- Im Befund ist **Übernehmen** hervorgehoben, wenn es einen Vorschlag gibt, sonst **Zum Datensatz**.
- Die Liste öffnet sich zusätzlich mit dem Filter **Meine Mandate**: die Befunde der Mandate, die eines deiner Teams direkt oder über die Verwaltung betreut, die Befunde der Mandate ohne Team (auch ihre Verwaltung hat keines) und die Befunde ohne Mandat. Nimm ihn mit **×** weg, um alle zu sehen.
- Die Liste öffnet sich mit dem Filter **Gewählte Mandate**: Sie zeigt die Befunde der Mandate, die du oben rechts im Firmenwechsler gewählt hast, und die Befunde ohne Mandat. Hast du oben rechts nur die Verwaltungsfirma gewählt oder alle Einträge angehakt, öffnet sich die Liste ohne diesen Filter und zeigt alle Befunde. Nimmst du ihn in der Suche mit **×** weg, siehst du die Befunde aller Mandate, die du sehen darfst.
- Mit den Filtern **Aktiv**, **Verworfen** und **Erledigt** und den Kategorien grenzt du die Liste ein. Unter **Gruppieren nach** findest du **Kategorie**, **Prüfung**, **Problem** und **Mandat**.
- Die fehlenden GWR-Kennungen von Gebäuden und Objekten stehen hier als Befunde der Prüfung **Fehlende GWR-Kennungen**.
