---
description: "atrion als Connector in Claude hinzufügen: MCP-Adresse eintragen, mit dem eigenen atrion-Login anmelden und die Dauer des Zugriffs wählen."
---

# Claude mit atrion verbinden

atrion in Claude als Connector hinzufügen, damit Claude mit deinen Mandaten, Parteien und Kontakten arbeiten kann.

## Wer darf das

Alle angemeldeten Personen. Claude darf danach genau das, was du in atrion darfst.

## Schritte

1. Kopiere die MCP-Adresse deiner atrion-Instanz, siehe [MCP-Einstellungen](mcp-einstellungen.md). Sie endet auf `/atrion/mcp`.
2. Öffne in Claude **Einstellungen › Connectors** und wähle **Benutzerdefinierten Connector hinzufügen**. Gib einen Namen ein, zum Beispiel atrion, füge die MCP-Adresse ein und klicke **Hinzufügen**, dann **Verbinden**.
3. Claude öffnet atrion. Melde dich an, falls du es noch nicht bist. atrion fragt, ob Claude zugreifen darf. Wähle, wie lange der Zugriff gelten soll, und klicke **Zulassen**.

    ![atrion fragt, ob Claude zugreifen darf](../../assets/screenshots/claude-verbinden/01-zustimmung.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255167805?dnt=1&title=0&byline=0&portrait=0" title="Video: Claude mit atrion verbinden" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- Claude registriert sich beim ersten Verbinden selbst. Ein Administrator muss nichts vorbereiten, ausser die Registrierung von Apps ist eingeschränkt oder aus, siehe [MCP-Einstellungen](mcp-einstellungen.md). atrion zeigt eine selbst registrierte App deshalb als «nicht von deiner Administration geprüft» an. Lass sie nur zu, wenn du die Verbindung selbst gestartet hast und die Rückleitungsadresse kennst.
- In einer Claude-Organisation fügt meist eine Administratorin den Connector für alle hinzu. Jede Person verbindet sich danach mit ihrem eigenen atrion-Login.
- Beenden kannst du die Verbindung selbst unter **Mein Profil › Verbundene Apps**, ein Administrator unter [Verbundene Apps](verbundene-apps.md).
- ChatGPT, Copilot Studio und andere Assistenten mit MCP verbinden sich auf dieselbe Weise über die MCP-Adresse.
- In ChatGPT fügst du die Adresse unter **Einstellungen › Apps und Connectors › Erstellen** ein, mit der Authentifizierung OAuth. In Copilot Studio wählst du **Tools › Tool hinzufügen › Model Context Protocol**, mit OAuth 2.0 und dynamischer Erkennung.
