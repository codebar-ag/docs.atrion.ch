---
description: "Ein Auskunftsbegehren nach Datenschutzgesetz in atrion beantworten: Begehren erfassen, Identität prüfen, Auskunft als PDF erstellen."
---

# Auskunft erteilen

Eine Person will wissen, welche Daten du über sie hast. Du hast 30 Tage Zeit für die Antwort.

<figure class="atrion-abbildung" markdown="0">
--8<-- "auskunft-ablauf.svg"
</figure>

## Wer darf das

Personen mit dem Recht **atrion Datenschutz: Export**.

## Schritte

1. Öffne **Verwaltung › Kontakte › Datenschutz** und erfasse das Begehren mit der Person und dem Datum unter **Eingegangen am**. atrion setzt **Fällig am** und erinnert die verantwortliche Person mit einer Aktivität.

    ![Begehren einer Person](../../../assets/screenshots/auskunft-erteilen/01-begehren.png)

2. Klicke auf **Identität prüfen** und halte fest, wie du die Person erkannt hast, zum Beispiel mit einem Ausweis.

    ![Identität der Person prüfen](../../../assets/screenshots/auskunft-erteilen/02-identitaet.png)

3. Klicke auf **Datenschutzauskunft erstellen**, wähle die Sprache und dann **Erstellen und ablegen**. Das PDF kannst du gleich herunterladen; es liegt auch bei den Dokumenten der Person.

    ![Auskunft erstellen und ablegen](../../../assets/screenshots/auskunft-erteilen/03-auskunft.png)

4. Übergib die Auskunft, klicke auf **Abschliessen** und wähle, wie sie zur Person ging.

    ![Begehren abschliessen](../../../assets/screenshots/auskunft-erteilen/04-abschliessen.png)

## Hinweise

- Die Auskunft nennt Personendaten, Adressen, Bankverbindungen, Mitgliedschaften, Verwendungen, Herkunft, Empfänger, Aufbewahrung und die Änderungen an den Daten.
- Ein Mietvertrag, der nie begann, steht als «kam nicht zustande» darin. Hast du Kontakte [zusammengeführt](../../verwaltung/kontakte-und-parteien/kontakt-pflegen.md#kontakte-zusammenfuhren), enthält die Auskunft auch die Änderungen, früheren Namen und KI-Aufrufe der gelöschten Kontakte.
- Zu jedem Empfänger nennt die Auskunft den Staat und, ausserhalb der Schweiz, die Garantie. Du trägst beides beim API-Client und beim KI-Provider ein: **Bearbeitung der Daten in** und **Garantie im Ausland**. Verspricht ein Empfänger nur ein Gebiet, wählst du **Gebiet statt Staat**. Bei OpenAI, Mistral und Anthropic schlägt atrion den Ort vor. Fehlt etwas, steht dort **Staat oder Garantie fehlt**.
- Andere Mitglieder einer Gemeinschaft stehen nur mit Namen und Rolle darin.
- Ohne Begehren erstellst du die Auskunft direkt am Kontakt: im Menü **⋮** neben dem Namen mit **Datenschutzauskunft erstellen**.
- Erteilst du keine Auskunft, wählst du **Ablehnen** und nennst den Grund.
- Ein beantwortetes Begehren wird archiviert, nie gelöscht.
