---
modul: atrion_api
version: 20.0.2.0.0
quelle: 04a4eee
description: "Die App atrion API: Programme über REST und KI-Assistenten wie Claude oder ChatGPT über MCP sicher an atrion anbinden."
---

# atrion API

Bindet andere Programme über REST und KI-Assistenten wie Claude, ChatGPT oder Copilot Studio über MCP an atrion an.

## Zweck

Jede Funktion von atrion steht auch als Schnittstelle bereit: für eine Buchhaltung, einen Import aus einem Altsystem oder einen KI-Assistenten, der in deinem Namen Mandate sucht oder Kontakte anlegt. Du bestimmst, wer Zugang hat, was er sieht und wie viel er fragen darf, und siehst jede Anfrage im Audit-Protokoll.

| Weg | Für wen |
|---|---|
| **API-Client** mit Client-ID und Client-Geheimnis | Programme, die selbständig arbeiten, zum Beispiel ein nächtlicher Export oder ein Import. Das Programm holt sich damit selbst ein Token (OAuth 2.0, Client Credentials). |
| **Verbundene App** | Apps wie Claude oder ChatGPT, mit denen sich eine Person mit ihrem eigenen Login verbindet und mit ihren eigenen Rechten arbeitet (OAuth 2.0 mit Anmeldung) |

Beide Wege laufen über OAuth 2.0. Feste Schlüssel, die nie ablaufen, nimmt atrion für REST und MCP nicht an.

## Installation

Unter **Apps** nach *atrion API* suchen und installieren. Hängt an [atrion](../benutzer/verwaltung/atrion.md). Es ist Schritt 4 der Einrichtung. Danach stehen unter **Administration › Schnittstellen** die Bereiche **API** und **MCP**. Beide sind gleich aufgebaut: **Übersicht** mit den Knöpfen **Aufrufe** und **Verbindungen**, die Clients, **Verbundene Apps**, was es gibt (**API-Endpunkte** oder **MCP-Werkzeuge**), **Einstellungen** und **Rate-Limits**. Die Aufrufe und Verbindungen stehen im Audit-Protokoll; die Knöpfe öffnen es schon gefiltert.

## Funktionen

| Funktion | Wo |
|---|---|
| [API-Client anlegen](einrichten/api-client-anlegen.md) | **Administration › Schnittstellen › API › API-Clients** |
| API-Endpunkte ansehen | **Administration › Schnittstellen › API › API-Endpunkte** |
| [Rate-Limits](einrichten/rate-limits.md) | **Administration › Schnittstellen › API › Rate-Limits** und **Administration › Schnittstellen › MCP › Rate-Limits** |
| [API-Aufrufe nachvollziehen](einrichten/api-protokolle.md) | Knöpfe **Aufrufe** und **Verbindungen** auf **Administration › Schnittstellen › API › Übersicht**, **Aufrufe** im API-Client |
| [API-Einstellungen](einrichten/api-einstellungen.md) | **Administration › Schnittstellen › API › Einstellungen** |
| [Claude mit atrion verbinden](../mcp/einrichten/claude-verbinden.md) | in Claude: **Einstellungen › Connectors** |
| [MCP-Einstellungen](../mcp/einrichten/mcp-einstellungen.md) | **Administration › Schnittstellen › MCP › Einstellungen** |
| [OAuth-Client anlegen](../mcp/einrichten/oauth-client-anlegen.md) | **Administration › Schnittstellen › MCP › OAuth-Clients** |
| [Eigenes Programm über MCP verbinden](../mcp/einrichten/mcp-schluessel.md) | **Administration › Schnittstellen › API › API-Clients** |
| [Verbundene Apps](../mcp/einrichten/verbundene-apps.md) | **Administration › Schnittstellen › MCP › Verbundene Apps** und **Administration › Schnittstellen › API › Verbundene Apps** |
| [MCP-Werkzeuge](../mcp/einrichten/mcp-werkzeuge.md) | **Administration › Schnittstellen › MCP › MCP-Werkzeuge** |
| [MCP-Aufrufe nachvollziehen](../mcp/einrichten/mcp-protokolle.md) | Knöpfe **Aufrufe** und **Verbindungen** auf **Administration › Schnittstellen › MCP › Übersicht** |

Technische Details stehen in der [API-Dokumentation](grundlagen.md) und der [MCP-Dokumentation](../mcp/mcp-server.md).

**Import aus einem Altsystem.** Der atrion Importer übernimmt Daten aus einem Altsystem über einen gewöhnlichen API-Client. Er darf, was der Benutzer des Clients darf: Mit der Rolle **atrion Administrator** legt er Verwaltungen und Teams an, hält bei jedem Datensatz fest, woher er stammt, und übernimmt Mandate in ihrem bisherigen Zustand (bereits beendete Mandate anlegen, aktivieren, kündigen und archivieren). Ein Probelauf des Importers steht als ein einziges Ereignis im Audit, nicht als Tausende von Änderungen. Was der Importer angelegt hat, bleibt wie jeder andere Datensatz: Einen ganzen Lauf auf einmal zurücknehmen oder alle Daten löschen kann man über die Schnittstelle nicht.

## Einstellungen

Unter **Administration › Schnittstellen › API › Einstellungen** (REST-API):

| Einstellung | Bedeutung |
|---|---|
| OpenAPI | Die Beschreibung der REST-Schnittstelle |
| Token für Client Credentials | Wie lange ein Token eines Programms gültig ist |
| Rate-Limits | Führt zur Liste der Grenzen, auch unter **Administration › Schnittstellen › API › Rate-Limits** |

Unter **Administration › Schnittstellen › MCP › Einstellungen**:

| Einstellung | Bedeutung |
|---|---|
| MCP-Adresse | Die Adresse, die du in Claude, ChatGPT oder Copilot Studio als Connector einträgst |
| Zustimmung, Längste Zustimmung | Wie lange eine verbundene App ohne neue Zustimmung arbeiten darf |
| Zugriffstoken | Wie lange ein Token gültig ist; die App erneuert es selbst |

## Rechte

Die Bereiche **API** und **MCP** sieht nur **atrion Administrator**. Ein API-Client sieht nur die Mandate, die du ihm freigibst, und mit **Nur lesen** kann er nichts ändern. Eine verbundene App arbeitet mit den Rechten der Person, die sie verbunden hat. Ein Client-Geheimnis zeigt atrion nur einmal an und speichert es nur verschlüsselt. Ein neues Geheimnis ersetzt das alte sofort. Wer einen Client deaktiviert, löscht damit alle seine Tokens.

**atrion Administrator** sieht im Audit-Protokoll die Aufrufe über REST und MCP und die Verbindungen, auch ohne die Rechte des [Audits](../benutzer/administration/audit/audit_trail.md); den Rest des Audits sieht nur, wer **Audit: Lesen** hat.
