---
description: "Die Kaution eines Mietvertrags in atrion führen: vereinbarter Betrag, Zahlung, Bank oder Versicherung und Freigabe nach dem Auszug."
---

# Kaution

Zu jedem Vertrag siehst du, welche Sicherheit vereinbart, geleistet und freigegeben ist.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**, bei den Mandaten, die sie sehen.

## Schritte

1. Öffne den Mietvertrag und den Reiter **Kaution** und klicke auf **Kaution hinzufügen**. Wähle die Art, trage den vereinbarten Betrag ein und nenne die Bank mit der IBAN oder die Versicherung mit der Policennummer.

    ![Kaution hinzufügen](../../../assets/screenshots/kaution/01-vereinbart.png)

2. Ist das Geld da, klickst du in der Zeile auf das Symbol **Zahlung eintragen** und trägst Datum und Betrag ein. Der Status wechselt auf **Teilweise geleistet** oder **Geleistet**.

    ![Zahlung einer Kaution eintragen](../../../assets/screenshots/kaution/02-zahlung.png)

3. Nach dem Auszug klickst du in der Zeile auf das Symbol **Kaution freigeben** und teilst die Kaution auf Mietpartei und Vermieterschaft auf. Beides zusammen ergibt den geleisteten Betrag.

    ![Kaution freigeben](../../../assets/screenshots/kaution/03-freigeben.png)

## Hinweise

- Es gibt fünf Arten: Barkaution, Kautionskonto, Bankgarantie, Kautionsversicherung und Anteilschein.
- Den Namen eines Symbols siehst du, wenn du mit der Maus darauf zeigst. Bank oder Versicherung und das Datum der Zahlung blendest du mit dem Symbol rechts im Kopf der Liste ein.
- Ist eine Kaution übernommen und niemand weiss mehr, wann sie bezahlt wurde, bleibt **Geleistet am** leer. Sie gilt trotzdem als geleistet. Die App [Datenqualität](../../datenqualitaet/index.md) nennt den Vertrag unter **Tag der Kaution**. Findest du den Tag, trägst du ihn an der Kaution mit **Stammdaten ändern** nach. Eine neue Zahlung braucht immer ihren Tag.
- Bei Wohnräumen sind höchstens drei Monatszinse erlaubt (Art. 257e OR). atrion rechnet mit dem Bruttomietzins und lehnt mehr ab, solange kein Grund erfasst ist.
- Ist eine Kaution schon höher, zum Beispiel aus einer früheren Vereinbarung oder mit der Liegenschaft übernommen, erfasst du sie, wie sie ist. Liegt der Betrag über dem Höchstbetrag, erscheint im Dialog das Feld **Grund über dem Höchstbetrag**: Nenne dort, warum. Für eine neue Vereinbarung ist das Feld nicht gedacht. Der Grund steht danach an der Kaution und in ihrem Verlauf, und die App [Datenqualität](../../datenqualitaet/index.md) meldet den Vertrag nicht mehr. Ohne Grund steht er dort unter **Höchstbetrag der Kaution**.

    ![Kaution über dem Höchstbetrag mit Grund](../../../assets/screenshots/kaution/04-ueber-dem-hoechstbetrag.png)

- Anteilscheine einer Wohnbaugenossenschaft zählen nicht zur Obergrenze, denn sie sind Kapital der Genossenschaft und keine Sicherheit. Zurückbezahlt werden sie nach den Statuten; der Filter **Anteilscheine zurückzuzahlen** zeigt sie nach dem Ende des Vertrags.
- Die Kaution steht am Hauptvertrag und kann die verknüpften Verträge mit abdecken. Dann zählen ihre Bruttomietzinse zur Obergrenze.
- Geld gehört auf ein Bankkonto auf den Namen der Mietpartei. Darum zeigt atrion bei der Barkaution einen Hinweis.
- Alle Kautionen stehen unter **Verwaltung › Mietverträge › Kautionen**. Die Filter **Kaution ausstehend** und **Kaution freizugeben** zeigen, wo etwas zu tun ist.
- Endet nur eure Bewirtschaftung, bleibt die Kaution erfasst und steht nicht unter **Kaution freizugeben**: Du übergibst sie der nächsten Bewirtschaftung, siehe [Liegenschaft beenden](../bestand/index.md#liegenschaft-beenden).
- Eine irrtümliche Freigabe nimmst du mit **Freigabe zurücknehmen** zurück und nennst den Grund.
- Ist die Kaution einmal geleistet, änderst du Art, Beträge und Zahlungsdatum nur noch mit einem Grund.
