---
description: "Welche Tabellen /json/2 von Odoo in atrion ablehnt und warum, und weshalb es keinen Import aus CSV oder Excel gibt. Exporte bleiben."
---

# Odoo-Schnittstelle und CSV-Import

Daten von atrion ändern sich nur auf drei Wegen: in der Weboberfläche, über die [REST-API](grundlagen.md) und über [MCP](../mcp/index.md). Die eigenen Wege von Odoo daneben sind für diese Daten geschlossen.

## Was /json/2 ablehnt

`/json/2` ist die Schnittstelle von Odoo, die jede Tabelle direkt liest und schreibt. Für die Tabellen von Odoo bleibt sie offen. Für die Daten von atrion lehnt sie jeden Aufruf ab, auch das Lesen:

| Daten | Tabelle | `/json/2` | Stattdessen |
|---|---|---|---|
| Alles, was atrion selbst mitbringt: Mandate, Parteien, Liegenschaften, Gebäude, Objekte, Mietverträge, Eingang, KI, Einstellungen, Teams und ihre Mitglieder | alle `atrion.*` | abgelehnt | REST-API, MCP, Weboberfläche |
| Kontakte mit ihren Adressen | `res.partner` | abgelehnt | REST-API, MCP, Weboberfläche |
| Bankverbindungen der Kontakte | `res.partner.bank` | abgelehnt | REST-API, MCP, Weboberfläche |
| Firmen: Jedes Mandat hat seine eigene | `res.company` | abgelehnt | REST-API, MCP, Weboberfläche |
| Dokumente der Mandate | `documents.document` | abgelehnt | REST-API, MCP, Weboberfläche |
| Übrige Tabellen von Odoo, zum Beispiel Buchungen, Konten und Steuern | zum Beispiel `account.move` | offen, mit den Rechten des Benutzers | |

Die Antwort hat den Status `403` und nennt den Weg über `/api/atrion/v1`. Dasselbe gilt für die älteren Wege von Odoo, `/jsonrpc` und `/xmlrpc`.

## Nur lesen: /json/1

Odoo hat daneben `/json/1`. Diese Schnittstelle liest eine Liste oder ein Formular so, wie es die Weboberfläche zeigt, und ändert nichts. Sie ist ausgeschaltet, bis die Systemadministration den Systemparameter `web.json.enabled` setzt. Dann liest damit auch Daten von atrion, wer Listen [exportieren](../benutzer/im-alltag/daten-austauschen/exportieren.md) darf, also jeder **atrion User**, mit seinen eigenen Rechten. Odoo nennt sie einen Versuch. Für Programme nimmst du die REST-API.

## Warum

- **Regeln:** atrion prüft bei jeder Änderung Rechte, Zeiträume, Gründe und Notizen. Eine Tabelle direkt zu beschreiben, umgeht die Texte und Abläufe dahinter.
- **Audit:** Eine Operation von atrion steht mit Namen, Client und Ergebnis im Audit. Ein direkter Zugriff zeigt nur, dass sich ein Feld geändert hat.
- **Beständigkeit:** Tabellen und Felder ändern sich mit atrion. Die Operationen haben eine Version, auf die sich dein Programm verlassen kann.
- **Grenzen des Clients:** Welche Mandate und Operationen ein API-Client sieht, legt atrion fest. `/json/2` kennt diese Grenzen nicht.

Kontakte, Bankverbindungen, Firmen und Dokumente liegen zwar in Tabellen von Odoo, gehören fachlich aber zu atrion. Darum gilt für sie dasselbe.

## Kein Import aus CSV oder Excel

Listen in atrion haben keinen Import aus einer CSV- oder Excel-Datei. Eine Datei kennt weder Probelauf über mehrere Listen noch Gründe, Notizen oder Verweise zwischen den Datensätzen; so entstehen Daten, die niemand mehr erklären kann.

- **Viele Datensätze übernehmen:** mit dem Sammelaufruf der REST-API, zuerst als Probelauf, siehe [Schreiben](grundlagen.md#schreiben).
- **Einzelne Datensätze erfassen:** in der Weboberfläche.
- **Exporte bleiben:** Mit der Rolle **atrion User** lädst du jede Liste, die du siehst, als Excel- oder CSV-Datei herunter, siehe [Exportieren](../benutzer/im-alltag/daten-austauschen/exportieren.md).
