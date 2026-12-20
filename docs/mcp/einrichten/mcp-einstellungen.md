---
description: "Die MCP-Einstellungen in atrion: die MCP-Adresse für Claude, ChatGPT oder Copilot Studio kopieren und festlegen, wie lange Verbindungen gelten."
---

# MCP-Einstellungen

Die Adresse finden, die du in Claude, ChatGPT oder Copilot Studio als Connector einträgst, und festlegen, wie lange eine Verbindung gilt.

## Wer darf das

Personen mit der Rolle **atrion Administrator** und Zugriff auf die Einstellungen.

## Schritte

1. Öffne **MCP › Konfiguration › Einstellungen**. Unter **MCP-Server** steht die **MCP-Adresse**. Mit dem Symbol daneben kopierst du sie. Unter **OAuth** legst du fest, wie lange eine Zustimmung gilt (**Zustimmung**, höchstens **Längste Zustimmung**) und wie lange ein Zugriffstoken gültig ist. Unter **Registrierung von Apps** legst du fest, ob sich Apps wie Claude oder ChatGPT selbst registrieren dürfen: **Jede App**, **Nur Apps mit erlaubtem Host für die Rückleitung** (dann trägst du die erlaubten Hosts ein, zum Beispiel `claude.ai, chatgpt.com`) oder **Aus**. Speichere.

    ![Öffne MCP › Konfiguration › Einstellungen](../../assets/screenshots/mcp-einstellungen/01-einstellungen.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255167781?dnt=1&title=0&byline=0&portrait=0" title="Video: MCP-Einstellungen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- Die Adresse ist immer die Adresse deiner Instanz mit `/atrion/mcp` am Ende, zum Beispiel `https://kunde.atrion.ch/atrion/mcp`.
- Gib die Adresse an alle weiter, die einen KI-Assistenten verbinden wollen, siehe [Claude mit atrion verbinden](claude-verbinden.md).
- Nach Ablauf der Zustimmung meldet sich die Person im Assistenten neu an.
- Mit **Aus** verbinden sich nur noch die OAuth-Clients, die ein Administrator angelegt hat, siehe [OAuth-Client anlegen](oauth-client-anlegen.md). Apps, die sich vorher registriert haben, funktionieren weiter.
- Eine App, die sich selbst registriert hat, zeigt atrion beim Zustimmen als «nicht von deiner Administration geprüft» an, mit dem Tag der Registrierung und der Adresse, an die die App zurückleitet.
- Jede Änderung an diesen Einstellungen protokolliert das Audit.
