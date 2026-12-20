---
description: "Was der Mietvertrag eines Objekts in atrion nennt: Bezeichnung, Nebenräume zur alleinigen Benützung, Räume zur Mitbenützung und eine Notiz."
---

# Objekt für den Mietvertrag

Im Reiter **Mietvertrag** eines Objekts hältst du fest, was der Mietvertrag ausser dem Objekt selbst nennt: das Kellerabteil, die Waschküche, den Velokeller und was sonst dazugehört.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**.

## Schritte

1. Öffne das Objekt unter **Verwaltung › Portfolio › Objekte** und wähle den Reiter **Mietvertrag**. Unter **Bezeichnung im Mietvertrag** steht, wie das Objekt im Vertrag heisst; ohne Eingabe gilt der Name des Objekts.

    ![Reiter Mietvertrag eines Objekts](../../../assets/screenshots/objekt-mietvertrag/01-reiter.png)

2. Unter **Nebenräume zur alleinigen Benützung** klickst du **Zeile hinzufügen** und wählst die **Art**, zum Beispiel Kellerabteil oder Estrichabteil, dann die **Nummer** des Raums (zum Beispiel K 05) und die **Fläche (m²)**. Ist der Raum selbst ein Objekt der Liegenschaft, wählst du es unter **Objekt des Raums**.

    ![Ein Kellerabteil als Nebenraum](../../../assets/screenshots/objekt-mietvertrag/02-nebenraum.png)

3. Unter **Zur Mitbenützung** hakst du an, was die Mieterschaft mit anderen teilt: Waschküche, Trocknungsraum, Velokeller, Garten, Bastelraum oder Dachterrasse. Was der Vertrag sonst nennt, zum Beispiel einen Platz auf dem Vorplatz, schreibst du unter **Notiz für den Mietvertrag**. Speichere mit **Speichern**.

    ![Mitbenützung und Notiz für den Mietvertrag](../../../assets/screenshots/objekt-mietvertrag/03-mitbenuetzung.png)

## Hinweise

- Die Arten der Nebenräume und die Räume zur Mitbenützung sind feste Listen in allen vier Sprachen, damit der Mietvertrag sie in der Sprache der Mieterschaft nennt.
- Ein Nebenraum, der selbst ein Objekt ist, muss zur selben Liegenschaft gehören; ein Objekt kann nicht sein eigener Nebenraum sein.
- Kamen Nebenräume und Mitbenützung früher als freier Text aus einem Import, hat atrion sie einmal in Zeilen und Haken übernommen. Was es nicht erkannt hat, steht wörtlich in der **Notiz für den Mietvertrag**.
- Über die Schnittstelle: `unit_update` mit `lease_name`, `ancillary_rooms`, `shared_use` und `lease_note`.
