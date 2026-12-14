---
description: "Das atrion-Audit einstellen: welche Änderungen, Anmeldungen, Aufrufe über API und MCP und Lesezugriffe protokolliert werden."
---

# Audit einstellen

Festlegen, was das Audit protokolliert und was nicht.

## Wer darf das

Personen mit dem Recht **Audit: Administrieren**.

## Schritte

1. Öffne **Audit › Konfiguration › Einstellungen**. Unter **1 Was wird protokolliert** wählst du Änderungen, Anmeldungen, den Umfang in der Oberfläche, Aufrufe über **API und MCP**, Cron-Läufe und sensible Lesezugriffe. Unter **2 Was wird ausgeschlossen** nimmst du einzelne Bereiche aus. Klicke **Speichern**.

    ![Öffne Audit › Konfiguration › Einstellungen](../../../assets/screenshots/audit-einstellungen/01-einstellungen.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255160152?dnt=1&title=0&byline=0&portrait=0" title="Video: Audit einstellen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- Jede Änderung dieser Einstellungen wird selbst als kritisches Ereignis protokolliert.
- Unter **Konfiguration** findest du ausserdem **Regeln**, die **Warteschlange** und **Partitionen und Grösse**.
