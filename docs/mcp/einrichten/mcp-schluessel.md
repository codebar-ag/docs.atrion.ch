---
description: "Ein eigenes Programm ohne Login über MCP mit atrion verbinden: Client-Geheimnis erzeugen und per OAuth 2.0 ein Token holen."
---

# Eigenes Programm über MCP verbinden

Einem eigenen Programm oder Agenten Zugang über MCP geben, ohne dass sich eine Person anmeldet. Das Programm meldet sich mit OAuth 2.0 (Client Credentials) an.

## Wer darf das

Personen mit der Rolle **atrion Administrator**.

## Schritte

1. Öffne **API › API-Clients** und öffne den Client, der Zugang bekommen soll, oder lege einen neuen an, siehe [API-Client anlegen](../../api/einrichten/api-client-anlegen.md). Wähle unter **OAuth-Scopes** **MCP** oder **REST und MCP**.

    ![Öffne API › API-Clients](../../assets/screenshots/mcp-schluessel/01-liste.png)

2. Klicke **Client-Secret erzeugen**. Kopiere **Client-ID** und **Client-Geheimnis** sofort und gib sie sicher weiter: atrion zeigt das Geheimnis nur dieses eine Mal.

    ![Klicke Client-Secret erzeugen](../../assets/screenshots/mcp-schluessel/02-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255167758?dnt=1&title=0&byline=0&portrait=0" title="Video: MCP-Schlüssel erzeugen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- Das Programm holt sich mit Client-ID und Client-Geheimnis unter `/atrion/oauth/token` ein Token (`grant_type=client_credentials`, `scope=mcp`) und schickt es bei jedem Aufruf als `Authorization: Bearer <token>` an die [MCP-Adresse](mcp-einstellungen.md). Läuft das Token ab, holt es ein neues, siehe [Grundlagen](../../api/grundlagen.md).
- Das Token darf, was der Client darf: dieselben Mandate und, bei **Nur lesen**, nur die lesenden Werkzeuge.
- Für Claude oder ChatGPT brauchst du keinen API-Client. Diese Assistenten melden sich mit dem Login der Person an, siehe [Claude mit atrion verbinden](claude-verbinden.md).
