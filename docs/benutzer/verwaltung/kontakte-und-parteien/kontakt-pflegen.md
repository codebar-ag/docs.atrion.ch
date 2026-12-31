---
description: "Einen Kontakt in atrion pflegen: Telefon, E-Mail und Website ändern, weitere Nummern ergänzen, Adressen mit Gültigkeit erfassen."
---

# Kontakt pflegen

Die Angaben eines bestehenden Kontakts ergänzen, zum Beispiel eine neue Mobilnummer oder eine Korrespondenzadresse.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**.

## Schritte

1. Öffne den Kontakt unter **Verwaltung › Kontakte › Kontakte**. Name, Adresse, Sprache, Zustellweg und die Hauptangaben **E-Mail**, **Telefon** und **Website** änderst du direkt im Formular. Eine leere **Website** steht hinter **Weitere Angaben**.

    ![Öffne den Kontakt unter Verwaltung › Kontakte › Kontakte](../../../assets/screenshots/kontakt-pflegen/01-formular.png)

2. Weitere Nummern und Adressen, zum Beispiel eine zweite Mobilnummer oder ein Fax, erfasst du im Reiter **Adressen und Kommunikation** unter **Weitere Kommunikation**: Klicke **Zeile hinzufügen**, wähle die **Art** (zum Beispiel Mobile) und trage die Nummer oder E-Mail-Adresse ein. Speichere mit **Speichern**.

    ![Unter Weitere Kommunikation eine Zeile hinzufügen](../../../assets/screenshots/kontakt-pflegen/02-kommunikation.png)

3. Im selben Reiter erfasst du oben weitere Adressen, zum Beispiel für Korrespondenz oder Rechnungen, jeweils mit **Gültig ab** und **Gültig bis**.

    ![Im selben Reiter weitere Adressen erfassen](../../../assets/screenshots/kontakt-pflegen/03-adressen.png)

## Hinweise

- **E-Mail**, **Telefon** und **Website** oben im Formular sind die Hauptangaben des Kontakts. Die anderen Apps sehen dieselben Werte, zum Beispiel **Kontakte** oder der Dialog für eine E-Mail. atrion bringt die Telefonnummer ins internationale Format, zeigt sie in Gruppen (+41 44 000 01 01) und schreibt die E-Mail-Adresse klein, wie bei den weiteren Einträgen.
- Eine Nummer, die nicht mehr gilt, schaltest du auf inaktiv, statt sie zu löschen. Sie bleibt grau in der Liste.
- Jede Änderung steht im Chatter rechts und im Audit.
- Einen Kontakt, den du nicht mehr brauchst, archivierst du. Das geht erst, wenn er nicht mehr Rechtsträger eines Mandats ist, das nicht archiviert ist, und nicht mehr Mitglied einer aktiven Partei. Sonst zeigt atrion beim Klick auf **Archivieren** alle Gründe auf einmal.
- Was die Prüfungen der App [Datenqualität](../../datenqualitaet/index.md) an einem Kontakt finden, zum Beispiel eine Telefonnummer im falschen Format oder eine mögliche Dublette, siehst du dort unter **Befunde**.

## Kontakte zusammenführen

Ist jemand doppelt erfasst, macht ein **atrion Administrator** aus zwei oder drei Kontakten einen.

1. Öffne **Verwaltung › Kontakte › Kontakte**, wähle die Kontakte mit den Kästchen links aus und klicke oben **Zusammenführen**.
2. Wähle unter **Kontakt, der bleibt** den richtigen und klicke **Zusammenführen**. Die anderen werden gelöscht.

    ![Zwei Kontakte zusammenführen](../../../assets/screenshots/kontakt-pflegen/04-zusammenfuehren.png)

- Mitgliedschaften, Adressen, Bankkonten, Mandate, Verlauf und Importkennung gehen auf den Kontakt über, der bleibt. Telefon, E-Mail und Website der anderen bleiben als Einträge unter **Weitere Kommunikation** erhalten.
- Ein Bankkonto, das von einem gelöschten Kontakt kommt, ist danach nicht mehr bestätigt. Vergleiche die IBAN und [bestätige es neu](../../datenqualitaet/index.md#bankkonten-der-mandate-bestatigen). Erfasste Einwände gegen Daten bleiben erhalten.
- Im Reiter **Verlauf** nennt der zugeklappte Abschnitt **Zusammengeführt** Nummer und Name der früheren Kontakte und den Tag. Importquelle, alte Nummer und Importkennung blendest du mit dem Symbol rechts im Kopf der Liste ein. Auch der Chatter nennt die früheren Kontakte mit Nummer und Name. Ein atrion Administrator sieht dort auch die **Frühere Datenbank-ID**, mit der das Audit und die Aufrufe eines KI-Providers sie weiterhin nennen; über die Schnittstelle heisst sie `former_id`. So finden eine Auskunft und eine Löschung auch, was unter dem früheren Kontakt steht.
- Wer ein Benutzerkonto hat, und deine eigene Firma, stehen schon in atrion. Erfasst ein atrion Administrator einen solchen Kontakt über die Schnittstelle, auch beim Import, übernimmt atrion den bestehenden, statt einen zweiten anzulegen: eine Person mit gleichem Namen und gleicher E-Mail-Adresse, die eigene Firma mit gleichem Namen und gleicher UID. Sonst entsteht ein zweiter Kontakt. Dann stehen beide in der Liste, und du führst sie zusammen.
- Ein Kontakt mit Benutzerkonto lässt sich nur mit einem Kontakt zusammenführen, der die gleiche E-Mail-Adresse hat, denn dorthin geht ein neues Passwort. Mit einer anderen Adresse braucht es das Recht, Benutzerkonten zu verwalten.
- atrion lehnt ab, wenn es nicht derselbe sein kann, zum Beispiel bei einer Person und einer Firma. Auch nicht zusammenführen lassen sich ein anonymisierter Kontakt und zwei Kontakte, die miteinander zu tun haben: eine Beziehung zueinander, gleichzeitig Mitglied derselben Partei, oder der eine bürgt für den anderen. atrion nennt den Grund.

![Der frühere Kontakt im Reiter Verlauf](../../../assets/screenshots/kontakt-pflegen/05-zusammengefuehrt.png)
