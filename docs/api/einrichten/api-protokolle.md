---
description: "Die Aufrufe der REST-API von atrion nachvollziehen: jede Anfrage und jede OAuth-Verbindung im Audit-Protokoll, mit Client, Person und Ergebnis."
---

# API-Aufrufe nachvollziehen

Sehen, welche Programme welche Anfragen über die REST-API an atrion geschickt haben und wann sie sich ein Token geholt haben.

## Wer darf das

Personen mit der Rolle **atrion Administrator**. Sie sehen im Audit-Protokoll nur die Aufrufe über REST und MCP und die Verbindungen, nicht den Rest des Audits.

## Schritte

1. Öffne **Administration › Schnittstellen › API**. Unten auf der **Übersicht** stehen die Knöpfe **Aufrufe** und **Verbindungen**.

    ![Öffne Administration › Schnittstellen › API](../../assets/screenshots/api-protokolle/01-uebersicht.png)

2. Klicke **Aufrufe**. atrion öffnet das Audit-Protokoll mit den **REST-Aufrufen** der letzten 7 Tage: Zeitstempel, Adresse, Ergebnis, Person und Kanal. Fehler sind rot. Mit dem Suchfeld grenzt du weiter ein.

    ![Klicke Aufrufe](../../assets/screenshots/api-protokolle/02-aufrufe.png)

3. Klicke in der Übersicht **Verbindungen**. Die Liste zeigt die letzten 30 Tage: wann ein Programm ein Token geholt hat, wann ein Client angelegt oder geändert wurde und wann eine Person eine App verbunden oder getrennt hat.

    ![Klicke Verbindungen](../../assets/screenshots/api-protokolle/03-verbindungen.png)

## Hinweise

- Entferne den Filter **Letzte 7 Tage** oder **Letzte 30 Tage**, um ältere Einträge zu sehen.
- Die Aufrufe eines einzelnen Programms öffnest du mit dem Knopf **Aufrufe** oben in seinem [API-Client](api-client-anlegen.md).
- Die Protokolle enthalten keine Tokens und keine Inhalte der Anfragen.
- Aufrufe von KI-Assistenten stehen unter [MCP-Aufrufe nachvollziehen](../../mcp/einrichten/mcp-protokolle.md).
- Die Liste ist Teil des [Audits](../../benutzer/administration/audit/aenderungen-nachvollziehen.md). Wer das Recht **Audit: Lesen** hat, findet dort unter **Administration › Überwachung › Audit › Protokolle** auch, was Personen in der Oberfläche getan haben.
