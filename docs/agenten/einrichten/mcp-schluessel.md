---
description: "Einen MCP-Schlüssel in atrion erzeugen, damit ein eigenes Programm oder ein KI-Assistent ohne Login über MCP auf atrion zugreift."
---

# MCP-Schlüssel erzeugen

Einem eigenen Programm oder Agenten Zugang über MCP geben, ohne dass sich eine Person anmeldet.

## Wer darf das

Personen mit der Rolle **atrion Administrator**.

## Schritte

1. Öffne **MCP › API-Clients** und öffne den Client, der Zugang bekommen soll, oder lege einen neuen an, siehe [API-Client anlegen](../../api/einrichten/api-client-anlegen.md).

    ![Öffne MCP › API-Clients](../../assets/screenshots/mcp-schluessel/01-liste.png)

2. Klicke **MCP-Schlüssel erzeugen**. Kopiere den Schlüssel sofort und gib ihn sicher weiter: atrion zeigt ihn nur dieses eine Mal.

    ![Klicke MCP-Schlüssel erzeugen](../../assets/screenshots/mcp-schluessel/02-schluessel.png)

## Hinweise

- Das Programm schickt den Schlüssel bei jedem Aufruf als `Authorization: Bearer <schlüssel>` an die [MCP-Adresse](mcp-adresse.md).
- Der Schlüssel darf, was der Client darf: dieselben Mandate und, bei **Nur lesen**, nur die lesenden Werkzeuge.
- Für Claude oder ChatGPT brauchst du keinen Schlüssel. Diese Assistenten melden sich mit dem Login der Person an, siehe [Claude mit atrion verbinden](claude-verbinden.md).
