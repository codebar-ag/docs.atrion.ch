---
description: "MCP-Aufrufe in atrion nachvollziehen: welcher KI-Assistent für welche Person zugegriffen hat, im Audit-Protokoll mit Ergebnis."
---

# MCP-Aufrufe nachvollziehen

Sehen, welche KI-Assistenten über MCP auf atrion zugegriffen haben, für wen und mit welchem Ergebnis.

## Wer darf das

Personen mit der Rolle **atrion Administrator**. Sie sehen im Audit-Protokoll nur die Aufrufe über REST und MCP und die Verbindungen, nicht den Rest des Audits.

## Schritte

1. Öffne **Administration › Schnittstellen › MCP**. Unten auf der **Übersicht** stehen die Knöpfe **Aufrufe** und **Verbindungen**.

    ![Öffne Administration › Schnittstellen › MCP](../../assets/screenshots/mcp-protokolle/01-uebersicht.png)

2. Klicke **Aufrufe**. atrion öffnet das Audit-Protokoll mit den **MCP-Aufrufen** der letzten 7 Tage: Zeitstempel, Ergebnis, Person und Kanal. Fehler sind rot. Mit dem Suchfeld grenzt du weiter ein.

    ![Klicke Aufrufe](../../assets/screenshots/mcp-protokolle/02-aufrufe.png)

## Hinweise

- Entferne den Filter **Letzte 7 Tage**, um ältere Aufrufe zu sehen.
- **Verbindungen** zeigt, wann sich ein Assistent angemeldet hat, wann eine Person eine App verbunden oder getrennt hat und wann ein Programm ein Token geholt hat.
- Welches Werkzeug ein Aufruf nutzte, siehst du mit den Spalten **Client** und **Operation**, die du über das Symbol rechts in der Kopfzeile der Liste einblendest.
- Die Protokolle enthalten keine Tokens und keine Inhalte der Aufrufe.
