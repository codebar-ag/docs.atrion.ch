---
description: "Soll-Mietzins eines Objekts in atrion erfassen, ändern und die Mietzinse einer Liegenschaft vergleichen, auch für viele Objekte auf einmal."
---

# Soll-Mietzins

Der Soll-Mietzins sagt, was ein Objekt pro Monat kosten soll: Nettomiete und Nebenkosten, ab einem bestimmten Tag. Er gilt unabhängig davon, ob das Objekt vermietet ist.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**. Eine Fehlerfassung löscht nur ein **atrion Administrator**.

## Schritte

1. Beim Erfassen eines Objekts trägst du die **Soll-Nettomiete** und, falls es welche gibt, **Akonto Nebenkosten** pro Monat ein. Ohne Soll-Nettomiete speichert atrion das Objekt nicht. Bei Objekten aus dem GWR fragt atrion die Mietzinse in einem Dialog ab.

2. Öffne das Objekt unter **Verwaltung › Portfolio › Objekte** und wähle den Reiter **Mietzins**. Du siehst den Soll-Mietzins von heute mit seinen Teilen und darunter alle früheren und künftigen.

    ![Reiter Mietzins eines Objekts](../../../assets/screenshots/soll-mietzins/01-reiter.png)

3. Klicke auf **Neuer Soll-Mietzins**, setze **Gültig ab** und trage die Beträge pro Monat ein. Die Beträge von heute stehen schon da. Mit **Speichern** endet der bisherige Soll-Mietzins am Tag davor.

    ![Neuer Soll-Mietzins](../../../assets/screenshots/soll-mietzins/02-neuer-soll-mietzins.png)

4. **Verwaltung › Portfolio › Mietzinse** zeigt alle Objekte mit Nettomiete, Nebenkosten und Bruttomiete, daneben die Nettomiete des heutigen Mietvertrags und die Abweichung. Fläche und Nettomiete pro m² und Jahr blendest du mit dem Symbol rechts im Kopf der Liste ein. Nur eine Liegenschaft siehst du über den Knopf **Soll-Mietzinse** in der Liegenschaft. Der Filter **Ohne Soll-Mietzins** zeigt ältere Objekte, bei denen er noch fehlt.

    ![Liste der Mietzinse](../../../assets/screenshots/soll-mietzins/03-mietzinse.png)

5. Für mehrere Objekte wählst du die Zeilen aus und klickst auf **Soll-Mietzinse erfassen**. Du trägst je Objekt eine Zeile ein, **Gültig ab** gilt für alle. Es werden alle Zeilen gespeichert oder keine; Zeilen, die du nicht änderst, bleiben, wie sie sind.

    ![Soll-Mietzinse mehrerer Objekte erfassen](../../../assets/screenshots/soll-mietzins/04-mehrere-erfassen.png)

## Hinweise

- An einem Tag gilt höchstens ein Soll-Mietzins. Frühere bleiben erhalten.
- Ein Objekt behält immer einen Soll-Mietzins: Der heutige endet nur mit dem nächsten, und den letzten korrigierst du, statt ihn zu löschen.
- Keinen Soll-Mietzins brauchen Objekte in Eigennutzung und im Stockwerkeigentum, solange sie niemand mietet. Aktivierst du dort einen Mietvertrag, verlangt atrion ihn.
- Ein neuer Mietvertrag übernimmt den Soll-Mietzins des Objekts als Vorschlag. Du kannst ihn dort ändern; eine Abweichung zeigt atrion an.
- Die Nettomiete eines Soll-Mietzinses liegt über 0, auch nach Abzug eines Rabatts.
- Endet die Liegenschaft oder das Objekt, archiviert atrion die Soll-Mietzinse, die erst danach gelten würden.
- Einen falschen Betrag oder Tag änderst du im Reiter **Mietzins** mit dem Symbol **Korrigieren** in der Zeile (Stift) und nennst den Grund. Das Symbol daneben, **Beenden**, setzt den letzten Tag. Den Namen siehst du, wenn du mit der Maus auf das Symbol zeigst. Ein Rabatt ist ein positiver Betrag und wird abgezogen.
- Ohne Fläche bleibt der Preis pro m² leer.
- Im Reiter **Mietzins** blendest du die **Nebenkosten** mit dem Symbol rechts im Kopf der Liste ein.
- Pro Durchgang erfasst du bis zu 500 Objekte. Für Excel wählst du die Zeilen aus und dann **Aktionen › Exportieren**, siehe [Exportieren](../../im-alltag/daten-austauschen/exportieren.md).
- Über die Schnittstelle: `unit_create` mit `target_rent`, `target_rent_create`, `target_rent_create_many`, `target_rent_end` und `target_rent_correct`.
