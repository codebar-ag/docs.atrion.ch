---
description: "Den Eingang von atrion einrichten: KI-Provider für die Erkennung wählen und eine E-Mail-Adresse für Post und Scanner setzen."
---

# Eingang einrichten

Der Eingang funktioniert sofort. Mit einem KI-Provider füllt atrion die Angaben selbst aus, mit einer E-Mail-Adresse nimmt er auch Mails und Scans an.

## Wer darf das

Für die KI Personen mit der Rolle **atrion Administrator**. Für die E-Mail-Adresse Personen mit Administratorrechten in Odoo (**Einstellungen**).

## Schritte

1. Öffne **KI › Verwendungen** und wähle **Dokumente erkennen**. Wähle den **Provider** und das **Modell**. Zur Auswahl stehen nur Provider, die Personendaten erhalten dürfen. **Aufrufe pro Tag** begrenzt, wie oft atrion ihn fragt. Kommen viele schlechte Scans oder Fotos, wähle auch für **Scans und Fotos lesen** einen Provider mit einem OCR-Modell; er erhält dann die Datei.

    ![Die Verwendung Dokumente erkennen](../../../assets/screenshots/eingang-einrichten/01-verwendung.png)

2. Öffne **Eingang › Konfiguration**. Gib unter **Adresse** einen Namen ein, zum Beispiel `dokumente`. Unter **E-Mails annehmen von** bestimmst du, wer dorthin schreiben darf: **Allen** oder nur **Bekannten Kontakten**. **Eigenen Mitarbeitenden** steht nur zur Wahl, wenn die Odoo-App **Mitarbeiter** installiert ist. Klicke auf **Speichern**.

    ![Die E-Mail-Adresse des Eingangs](../../../assets/screenshots/eingang-einrichten/02-adresse.png)

3. Richte deinen Scanner so ein, dass er an diese Adresse sendet. Jeder Anhang wird ein eigenes Dokument im Eingang.

## Hinweise

- Gib einen Provider nur für Personendaten frei, wenn du mit ihm einen Vertrag zur Auftragsbearbeitung hast. Mehr dazu unter [Datenschutz](atrion_inbox.md#datenschutz).
- Ohne Provider liest atrion die Dokumente trotzdem, und die Suche findet ihren Text. Mandat und Liegenschaft schlägt es nur vor, wenn im Text eine Referenz von atrion steht, zum Beispiel D-2026-0001. Dokumentart, Adresse, Namen und Daten erkennt es ohne Provider nicht; diese Angaben füllst du selbst aus.
- Ist der Provider nicht erreichbar, warten die Dokumente, und atrion versucht es später noch einmal. Du kannst sie trotzdem ablegen.
- Damit E-Mails ankommen, muss dein Hosting-Partner den Posteingang der Domain mit atrion verbinden.
- Gib den Personen, die den Eingang bearbeiten, die Rolle **atrion Eingang: Ablegen**.
