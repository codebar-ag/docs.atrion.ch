---
description: "In atrion prüfen, welche Mandate eine Person sieht: eingetragene Verwaltungen, sichtbare, nur betreute und nicht sichtbare Mandate."
---

# Wer sieht was

Prüfen, welche Mandate eine Person sieht und warum, bevor du ihre Verwaltungen oder Teams änderst.

## So hängt es zusammen

<figure class="atrion-abbildung" markdown="0">
--8<-- "wer-sieht-was.svg"
</figure>

Eine Person sieht die Mandate jeder Verwaltung, in der sie eingetragen ist, und die Mandate, die sie selbst eröffnet hat, solange diese im Entwurf sind. Sobald ein Mandat aktiviert ist, zählt nur noch seine Verwaltung. Ein **Team** betreut Mandate nur zur Information: Wer im Team ist, aber nicht in der Verwaltung des Mandats eingetragen, sieht das Mandat nicht. atrion Administrator sieht immer alle Mandate.

## Wer darf das

Personen mit der Rolle **atrion Administrator**.

## Schritte

1. Öffne die App **Berechtigungen**. Sie startet auf **Wer sieht was** und bittet dich, einen Benutzer in die Suche zu setzen.

    ![Wer sieht was ohne Benutzer](../../../assets/screenshots/wer-sieht-was/01-leer.png)

2. Tippe den Namen der Person in die Suche und drücke die Eingabetaste, oder wähle **Suchen Benutzer für: …**. Mit dem Pfeil davor siehst du die passenden Personen einzeln und wählst eine davon.

    ![Eine Person in der Suche](../../../assets/screenshots/wer-sieht-was/02-person-suchen.png)

3. Die Person steht nun als **Benutzer** in der Suche, und du siehst alle Mandate. In jeder Verwaltung zeigt ein Feld, ob die Person dort **eingetragen** ist oder **nicht eingetragen**. Die Karten der Mandate zeigen, was sie sieht:

    | Karte | Bedeutung |
    |---|---|
    | normal | Die Person sieht das Mandat. |
    | orange | Ihr Team betreut das Mandat, sie sieht es aber nicht, weil sie in seiner Verwaltung nicht eingetragen ist. |
    | blass | Die Person sieht das Mandat nicht. |

    Hier ist Jutta Musterfrau in **ZH · Bewirtschaftung Zürich** eingetragen und sieht deren Mandate. Ihr Team betreut **2001 · STWEG Sonnenhalde**, das sie nicht sieht. Die Mandate in Bern sieht sie nicht. Fährst du mit der Maus über eine Karte, nennt atrion den Grund.

    ![Die Mandate aus Sicht von Jutta Musterfrau](../../../assets/screenshots/wer-sieht-was/03-karte.png)

4. Mit dem Pfeil rechts in der Suche öffnest du die Filter. Neben **Aktiv**, den Mandatsarten und den Zuständen gibt es für die gesetzte Person **Sieht**, **Betreut, sieht nicht** und **Sieht nicht**. Wähle zum Beispiel **Betreut, sieht nicht**.

    ![Die Filter für die gesetzte Person](../../../assets/screenshots/wer-sieht-was/04-filter-recht.png)

5. Jetzt bleiben nur die Mandate, die das Team der Person betreut, ohne dass sie sie sieht. Soll sie diese Mandate sehen, trägst du sie in die Verwaltung ein, unter [Personen einer Verwaltung](personen-einer-verwaltung.md) oder [Verwaltungen und Teams einer Person](verwaltungen-einer-person.md).

    ![Nur die betreuten Mandate, die sie nicht sieht](../../../assets/screenshots/wer-sieht-was/05-gefiltert.png)

## Hinweise

- Die Seite zeigt nur. Rechte änderst du über die Verwaltungen und Teams der Person.
- Der Firmenwechsler oben rechts ändert nichts daran, was eine Person sehen darf. Ein dort gewähltes Mandat setzt in Listen wie **Kontakte**, **Parteien**, **Liegenschaften** oder **Befunde** nur den Filter **Gewählte Mandate**; ohne ihn sieht die Person alles aus allen Mandaten, die sie sehen darf.
- Wie in der [Übersicht](../../verwaltung/uebersicht.md) ist der Filter **Aktiv** schon gesetzt; nimm ihn weg, um auch beendete und archivierte Mandate zu prüfen.
- Bei einer Person mit der Rolle **atrion Administrator** steht in jeder Verwaltung **Administrator**: Sie sieht alle Mandate.
- Mit **×** beim **Benutzer** in der Suche nimmst du die Person wieder heraus und kannst eine andere setzen.
