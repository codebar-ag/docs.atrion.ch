---
description: "Das atrion-Audit einstellen: welche Änderungen, Anmeldungen, Aufrufe über API und MCP und Lesezugriffe protokolliert werden."
---

# Audit einstellen

Festlegen, was das Audit protokolliert und was nicht.

## Wer darf das

Personen mit dem Recht **Audit: Administrieren**. Die Zugangsdaten des Zeitstempeldienstes ändert nur, wer zugleich **Administrator der Einstellungen** ist; solange Zugangsdaten gespeichert sind, gilt das auch für seine Adresse. Das Konto der Administration hat beides von Anfang an.

## Schritte

1. Öffne **Audit › Konfiguration › Einstellungen**. Unter **1 Was wird protokolliert** wählst du Änderungen, Anmeldungen, den Umfang in der Oberfläche, Aufrufe über **API und MCP**, Cron-Läufe und sensible Lesezugriffe. Unter **2 Was wird ausgeschlossen** nimmst du einzelne Bereiche aus. Klicke **Speichern**.

    ![Öffne Audit › Konfiguration › Einstellungen](../../../assets/screenshots/audit-einstellungen/01-einstellungen.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255160152?dnt=1&title=0&byline=0&portrait=0" title="Video: Audit einstellen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- Jede Änderung dieser Einstellungen wird selbst als kritisches Ereignis protokolliert.
- Dieselben Einstellungen stehen im Bereich **Audit** der Einstellungen von Odoo. Dort brauchst du zusätzlich das Recht **Administrator der Einstellungen**.
- Weiter unten legst du unter **3 Maskierung sensibler Daten** fest, was das Audit unkenntlich macht, und unter **5 Integrität** den Zeitstempeldienst. Er wirkt erst, wenn dein Hosting-Partner das Zertifikat des Dienstes auf dem Server hinterlegt hat.
- Unter **4 Aufbewahrung und Grösse** siehst du, wie gross das Protokoll ist und wie stark es wächst. Eine Frist gibt es nicht: Einträge werden nie gelöscht.
- Änderungen an Benutzern, Rechten, Schlüsseln, API-Clients, verbundenen Apps und KI-Providern protokolliert das Audit immer, auch wenn **Änderungen** ausgeschaltet ist oder die Person unter **Technische Benutzer** steht.
- Unter **Konfiguration** findest du ausserdem die **Regeln** und die **Warteschlange**. Die Regeln mit der Quelle **Im Code** bringt atrion selbst mit, zum Beispiel für Passwörter und Schlüssel; sie sind gesperrt und lassen sich weder ändern noch ausschalten.
