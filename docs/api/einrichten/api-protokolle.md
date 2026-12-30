---
description: "Die Aufrufe der REST-API von atrion nachvollziehen: jede Anfrage und jede OAuth-Verbindung im Audit-Protokoll, mit Client, Person und Ergebnis."
---

# API-Aufrufe nachvollziehen

Sehen, welche Programme welche Anfragen über die REST-API an atrion geschickt haben und wann sie sich ein Token geholt haben.

## Wer darf das

Personen mit der Rolle **atrion Administrator**. Sie sehen im Audit-Protokoll nur die Aufrufe über REST und MCP und die Verbindungen, nicht den Rest des Audits.

## Schritte

1. Öffne die App **API**. Unten auf der **Übersicht** stehen die Knöpfe **Aufrufe** und **Verbindungen**.

    ![Öffne die App API](../../assets/screenshots/api-protokolle/01-uebersicht.png)

2. Klicke **Aufrufe**. atrion öffnet das Audit-Protokoll mit den **REST-Aufrufen** der letzten 7 Tage: Zeitstempel, Operation, Ergebnis, Person und Kanal. Die Operation steht in der Spalte **Text**, zum Beispiel `mandate.create`. Fehler sind rot. Welches Programm aufgerufen hat, zeigt die Spalte **Client**, die du über das Symbol rechts in der Kopfzeile der Liste einblendest. Mit dem Suchfeld grenzt du weiter ein.

    ![Klicke Aufrufe](../../assets/screenshots/api-protokolle/02-aufrufe.png)

3. Klicke in der Übersicht **Verbindungen**. Die Liste zeigt die letzten 30 Tage: wann ein Programm ein Token geholt hat, wann ein Client angelegt, geändert oder deaktiviert wurde, wann eine Person eine App verbunden oder getrennt hat, abgelehnte Anmeldungen, überschrittene Rate-Limits und Probeläufe.

    ![Klicke Verbindungen](../../assets/screenshots/api-protokolle/03-verbindungen.png)

## Hinweise

- Entferne den Filter **Letzte 7 Tage** oder **Letzte 30 Tage**, um ältere Einträge zu sehen.
- Die Aufrufe eines einzelnen Programms öffnest du mit dem Knopf **Aufrufe** oben in seinem [API-Client](api-client-anlegen.md).
- Die Protokolle enthalten keine Tokens und keine Inhalte der Anfragen. Die Adresse steht in der Spalte **Detail**, die du ebenfalls einblendest, und nur als Muster, ohne Nummern und Parameter.
- Ein Probelauf und ein fehlgeschlagener Eintrag eines Sammelaufrufs hinterlassen keine Geschäftsereignisse, denn es wurde nichts gespeichert. Der Aufruf selbst steht in der Liste, ein Probelauf mit dem Zusatz «(Probelauf)», zum Beispiel `batch (Probelauf)`. Mit den Filtern **Probelauf** und **Ohne Probeläufe** zeigst du nur sie oder blendest sie aus. Ein Sammelaufruf als Probelauf steht zusätzlich als **Probelauf** unter **Verbindungen**, mit der Zahl der Einträge und der Fehler.
- Ereignisse nennen einen Client und andere Datensätze mit ihrem Code oder ihrer Nummer, nie mit einer internen Datenbanknummer.
- Lässt sich eine Änderung an einem API-Client, einem OAuth-Client oder einer verbundenen App nicht protokollieren, lehnt atrion sie ab.
- Einträge werden nie gelöscht.
- Ein Klick auf eine Zeile öffnet den Aufruf. Was er geändert und gelesen hat und was sonst in derselben Sitzung geschah, zeigt atrion nur Personen mit dem Recht **Audit: Lesend**.
- Aufrufe von KI-Assistenten stehen unter [MCP-Aufrufe nachvollziehen](../../mcp/einrichten/mcp-protokolle.md).
- Die Liste ist Teil des [Audits](../../benutzer/administration/audit/aenderungen-nachvollziehen.md). Wer das Recht **Audit: Lesend** hat, findet dort unter **Audit › Protokolle** auch, was Personen in der Oberfläche getan haben.
