---
modul: atrion_api
version: 20.0.1.0.0
quelle: e81cb83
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

Unter **Apps** nach *atrion API* suchen und installieren. Hängt an [atrion](atrion.md). Es ist Schritt 4 der [Einrichtung](../../benutzer/einrichtung/index.md). Danach erscheinen auf der Startseite die Apps **API** und **MCP**.

## Funktionen

| Funktion | Wo |
|---|---|
| [API-Client anlegen](../../api/einrichten/api-client-anlegen.md) | **API › API-Clients** |
| [Rate-Limits](../../api/einrichten/rate-limits.md) | **API › Rate-Limits** |
| [REST-Anfragen nachvollziehen](../../api/einrichten/api-protokolle.md) | **API › Logs › REST-Anfragen** |
| [API-Einstellungen](../../api/einrichten/api-einstellungen.md) | **API › Einstellungen** |
| [Claude mit atrion verbinden](../../agenten/einrichten/claude-verbinden.md) | in Claude: **Einstellungen › Connectors** |
| [MCP-Einstellungen](../../agenten/einrichten/mcp-einstellungen.md) | **MCP › Einstellungen** |
| [OAuth-Client anlegen](../../agenten/einrichten/oauth-client-anlegen.md) | **MCP › OAuth-Clients** |
| [MCP-Schlüssel erzeugen](../../agenten/einrichten/mcp-schluessel.md) | **API › API-Clients** |
| [Verbundene Apps](../../agenten/einrichten/verbundene-apps.md) | **MCP › Verbundene Apps** |
| [MCP-Werkzeuge](../../agenten/einrichten/mcp-werkzeuge.md) | **MCP › MCP-Werkzeuge** |
| [MCP-Aufrufe nachvollziehen](../../agenten/einrichten/mcp-protokolle.md) | **MCP › Logs › MCP-Aufrufe** |

Technische Details stehen in der [API-Dokumentation](../../api/grundlagen.md) und der [MCP-Dokumentation](../../agenten/mcp-server.md).

**Import aus einem Altsystem.** Ein API-Client mit dem Häkchen **Import** übernimmt Daten aus einem Altsystem. Er darf Mandate in ihrem bisherigen Zustand übernehmen: ein bereits beendetes Mandat direkt als gekündigt anlegen und Mandate aktivieren, kündigen und archivieren. Das geht nur über den Import-Weg und nur für einen aktiven Import-Client, nie über die normale Schnittstelle oder die Oberfläche.

## Einstellungen

Unter **API › Einstellungen** (REST-API):

| Einstellung | Bedeutung |
|---|---|
| OpenAPI | Die Beschreibung der REST-Schnittstelle |
| Token für Client Credentials | Wie lange ein Token eines Programms gültig ist |
| Rate-Limits | Führt zur Liste der Grenzen |

Unter **MCP › Einstellungen**:

| Einstellung | Bedeutung |
|---|---|
| MCP-Adresse | Die Adresse, die du in Claude, ChatGPT oder Copilot Studio als Connector einträgst |
| Zustimmung, Längste Zustimmung | Wie lange eine verbundene App ohne neue Zustimmung arbeiten darf |
| Zugriffstoken | Wie lange ein Token gültig ist; die App erneuert es selbst |

## Rechte

Die Apps **API** und **MCP** sieht nur **atrion Administrator**. Ein API-Client sieht nur die Mandate, die du ihm freigibst, und mit **Nur lesen** kann er nichts ändern. Eine verbundene App arbeitet mit den Rechten der Person, die sie verbunden hat. Schlüssel und Geheimnisse zeigt atrion nur einmal an und speichert sie nur verschlüsselt.
