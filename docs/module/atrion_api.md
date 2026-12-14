---
modul: atrion_api
version: 20.0.1.0.0
quelle: 2032733fd1c444e779f094130a62ba5442ca8133
description: "Die App atrion API: Programme über REST und KI-Assistenten wie Claude oder ChatGPT über MCP sicher an atrion anbinden."
---

# atrion API

Bindet andere Programme über REST und KI-Assistenten wie Claude, ChatGPT oder Copilot Studio über MCP an atrion an.

## Zweck

Jede Funktion von atrion steht auch als Schnittstelle bereit: für eine Buchhaltung, einen Import aus einem Altsystem oder einen KI-Assistenten, der in deinem Namen Mandate sucht oder Kontakte anlegt. Du bestimmst, wer Zugang hat, was er sieht und wie viel er fragen darf, und siehst jede Anfrage im Log.

| Weg | Für wen |
|---|---|
| **API-Client** mit Schlüssel | Programme, die selbständig arbeiten, zum Beispiel ein nächtlicher Export oder ein Import |
| **OAuth** | Apps wie Claude oder ChatGPT, mit denen sich eine Person mit ihrem eigenen Login verbindet und mit ihren eigenen Rechten arbeitet |

## Installation

Unter **Apps** nach *atrion API* suchen und installieren. Hängt an [atrion](atrion.md). Es ist Schritt 4 der [Einrichtung](../einrichtung/index.md). Danach erscheinen auf der Startseite die Apps **API** und **MCP**.

## Funktionen

| Funktion | Wo |
|---|---|
| [API-Client anlegen](../benutzer/administration/api/api-client-anlegen.md) | **API › API-Clients** |
| [OAuth-Client anlegen](../benutzer/administration/api/oauth-client-anlegen.md) | **API › OAuth-Clients** |
| [Rate-Limits](../benutzer/administration/api/rate-limits.md) | **API › Rate-Limits** |
| [REST-Anfragen nachvollziehen](../benutzer/administration/api/api-protokolle.md) | **API › Logs** |
| [API-Einstellungen](../benutzer/administration/api/api-einstellungen.md) | **Einstellungen › atrion API** |
| [Claude mit atrion verbinden](../benutzer/administration/mcp/claude-verbinden.md) | in Claude: **Einstellungen › Connectors** |
| [MCP-Adresse finden](../benutzer/administration/mcp/mcp-adresse.md) | **Einstellungen › atrion API › Adressen** |
| [MCP-Schlüssel erzeugen](../benutzer/administration/mcp/mcp-schluessel.md) | **MCP › API-Clients** |
| [Verbundene Apps](../benutzer/administration/mcp/verbundene-apps.md) | **MCP › Verbundene Apps** |
| [MCP-Werkzeuge](../benutzer/administration/mcp/mcp-werkzeuge.md) | **MCP › MCP-Werkzeuge** |
| [MCP-Aufrufe nachvollziehen](../benutzer/administration/mcp/mcp-protokolle.md) | **MCP › Logs** |

Technische Details stehen in der [API-Dokumentation](../technik/api/index.md) und der [MCP-Dokumentation](../technik/mcp/index.md).

**Import aus einem Altsystem.** Ein API-Client mit dem Häkchen **Import** übernimmt Daten aus einem Altsystem. Er darf Mandate in ihrem bisherigen Zustand übernehmen: ein bereits beendetes Mandat direkt als gekündigt anlegen und Mandate aktivieren, kündigen und archivieren. Das geht nur über den Import-Weg und nur für einen aktiven Import-Client, nie über die normale Schnittstelle oder die Oberfläche.

## Einstellungen

Unter **Einstellungen › atrion API**:

| Einstellung | Bedeutung |
|---|---|
| MCP-Adresse | Die Adresse, die du in Claude, ChatGPT oder Copilot Studio als Connector einträgst |
| OpenAPI | Die Beschreibung der REST-Schnittstelle |
| Zustimmung, Längste Zustimmung | Wie lange eine verbundene App ohne neue Zustimmung arbeiten darf |
| Access Token, Client-Credentials-Token | Wie lange ein Token gültig ist |
| Rate-Limits | Führt zur Liste der Grenzen |

## Rechte

Die Apps **API** und **MCP** sieht nur **atrion Administrator**. Ein API-Client sieht nur die Mandate, die du ihm freigibst, und mit **Nur lesen** kann er nichts ändern. Eine verbundene App arbeitet mit den Rechten der Person, die sie verbunden hat. Schlüssel und Geheimnisse zeigt atrion nur einmal an und speichert sie nur verschlüsselt.
