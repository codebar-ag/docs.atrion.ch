---
description: "Die Protokolle der REST-API von atrion: Aufrufe und OAuth-Verbindungen mit Zeit, Client, Person, Status und Ergebnis."
---

# API-Aufrufe nachvollziehen

Sehen, welche Programme welche Anfragen über die REST-API an atrion geschickt haben.

## Wer darf das

Personen mit der Rolle **atrion Administrator**.

## Schritte

1. Öffne **API › Protokolle**. Wähle **Aufrufe**.

    ![Öffne API › Protokolle](../../assets/screenshots/api-protokolle/01-menue.png)

2. Die Liste zeigt die letzten 7 Tage mit Zeitstempel, Client, Person, Aufruf, Status, Ergebnis und Dauer. Mit dem Suchfeld grenzt du weiter ein.

    ![Die Liste zeigt die letzten 7 Tage mit Zeitstempel, Client, Person, Aufruf, Status, Ergebnis und Dauer](../../assets/screenshots/api-protokolle/02-rest.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255167683?dnt=1&title=0&byline=0&portrait=0" title="Video: REST-Anfragen nachvollziehen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- Entferne den Filter **Letzte 7 Tage**, um ältere Anfragen zu sehen.
- Unter **Verbindungen** siehst du, wann sich ein Programm ein Token geholt hat und wann eine Person eine App verbunden hat.
- Die Protokolle enthalten keine Tokens und keine Inhalte der Anfragen.
- Aufrufe von KI-Assistenten stehen unter [MCP-Aufrufe nachvollziehen](../../mcp/einrichten/mcp-protokolle.md).
- Was Personen in der Oberfläche getan haben, siehst du im [Audit](../../benutzer/administration/audit/audit-dashboard.md).
