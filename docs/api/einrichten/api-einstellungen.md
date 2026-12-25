---
description: "Die API-Einstellungen in atrion: die OpenAPI-Beschreibung finden, die Gültigkeit von Client-Tokens festlegen und die Rate-Limits öffnen."
---

# API-Einstellungen

Die Beschreibung der REST-Schnittstelle finden und festlegen, wie lange Tokens von Programmen gelten.

## Wer darf das

Personen mit der Rolle **atrion Administrator** und Zugriff auf die Einstellungen.

## Schritte

1. Öffne **Administration › Schnittstellen › API › Einstellungen**. Unter **REST-API** findest du den Link zur **OpenAPI**-Beschreibung, legst unter **Token für Client Credentials** fest, wie lange ein Token eines Programms gilt, und öffnest die **Rate-Limits**. Speichere.

    ![Öffne Administration › Schnittstellen › API › Einstellungen](../../assets/screenshots/api-einstellungen/01-einstellungen.png)

## Hinweise

- Alles Technische zur Schnittstelle steht unter [Grundlagen](../grundlagen.md).
- Die Einstellungen für KI-Assistenten, etwa die MCP-Adresse, stehen unter [MCP-Einstellungen](../../mcp/einrichten/mcp-einstellungen.md).
- Jede Änderung an diesen Einstellungen protokolliert das Audit.
