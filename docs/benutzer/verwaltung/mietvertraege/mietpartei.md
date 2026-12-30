---
description: "Mietpartei in atrion: Ehepaar, Wohngemeinschaft oder Firma als eine Partei, Solidarhaftung, Bürgschaft und Wechsel der Mietpartei."
---

# Mietpartei und Bürgschaft

Ein Vertrag hat an jedem Tag genau eine Mietpartei: eine Person, eine Firma oder eine Gemeinschaft wie ein Ehepaar oder eine Wohngemeinschaft.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**, bei den Mandaten, die sie sehen.

## Schritte

1. Öffne den Mietvertrag und den Reiter **Mietpartei**. Du siehst die Mitglieder, alle bisherigen Mietparteien und wohin Briefe und Rechnungen gehen.

    ![Reiter Mietpartei mit Mitgliedern](../../../assets/screenshots/mietpartei/01-reiter.png)

2. Übernimmt eine andere Partei den Vertrag, zum Beispiel eine Person nach einer Trennung, klickst du auf **Mietpartei wechseln**. Wähle die neue Mietpartei, das Datum und den Grund. Die bisherige endet am Vortag.

    ![Mietpartei wechseln](../../../assets/screenshots/mietpartei/02-wechsel.png)

3. Klicke auf **Bürgschaft hinzufügen** und wähle, wer bürgt, dazu den Betrag und die Gültigkeit.

    ![Bürgschaft hinzufügen](../../../assets/screenshots/mietpartei/03-buergschaft.png)

4. Endet eine Bürgschaft, klickst du in ihrer Zeile auf **Beenden** und wählst den letzten Tag und den Grund, zum Beispiel weil die Vermieterschaft sie freigibt. Sie bleibt im Verlauf.

    ![Bürgschaft mit Grund beenden](../../../assets/screenshots/mietpartei/04-buergschaft-beenden.png)

## Hinweise

- Zieht jemand in eine Wohngemeinschaft ein oder aus, änderst du die Mitglieder der [Partei](../kontakte-und-parteien/parteien.md) mit dem Datum. Der Vertrag bleibt derselbe.
- Mitglieder einer Gemeinschaft haften solidarisch. Ist etwas anderes vereinbart, nimmst du im Entwurf den Haken bei **Solidarhaftung** weg.
- Wer als Mietpartei haftet, kann nicht auch bürgen.
- Betrag, Daten oder Grund einer Bürgschaft korrigierst du mit **Korrigieren** in ihrer Zeile und einer Notiz.
- Wechselt die Mietpartei am Hauptvertrag, gehen die verknüpften Verträge mit. Nimmst du einen davon aus der Liste, behält er seine Mietpartei und ist nicht mehr verknüpft.
- Ein [persönlicher Rabatt](mietzins.md#hinweise) gilt nur für die bisherige Mietpartei. Beim Wechsel erfasst atrion ab diesem Tag einen Mietzins ohne ihn.
- Briefe und Rechnungen gehen an die Adresse der Mietpartei. Unter **Briefe an** und **Rechnungen an** wählst du stattdessen das Objekt oder einen Kontakt.
- Über die Schnittstelle: `lease_change_tenant`, `lease_guarantee_create` und `lease_guarantee_end`.
