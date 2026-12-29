---
modul: atrion_inbox
version: 20.0.1.0.0
quelle: c1411919
description: "atrion Eingang: eingehende Dokumente lesen, erkennen und am richtigen Mandat ablegen, mit klaren Regeln für den Datenschutz."
---

# App Eingang

Eingehende Dokumente an einem Ort: atrion liest sie, erkennt, worum es geht, und legt sie dort ab, wo du arbeitest.

## Zweck

Kündigungen, Policen, Rechnungen und Rapporte kommen auf vielen Wegen. Im Eingang warten sie, bis klar ist, zu welchem Mandat, welcher Liegenschaft und welchem Objekt sie gehören. atrion liest den Text, erkennt mit einem KI-Provider die Angaben, vergleicht sie mit deinen Stammdaten und setzt nur, was genau einmal passt. Alles andere entscheidest du. Eine Partei, zum Beispiel die Mieterin einer Kündigung, bestätigt immer eine Person.

## Installation

Die App gehört zu jeder Installation von atrion, du installierst sie nicht einzeln. Sie baut auf den Apps [Dokumente](../dokumente/atrion_documents.md) und [KI](../../administration/ki/atrion_ai.md) auf. Für Scans und Fotos braucht der Server die Programme Tesseract und Poppler; das richtet dein Hosting-Partner ein, und die Vorprüfung zeigt, ob sie da sind.

## Funktionen

| Funktion | Wo |
|---|---|
| [Dokumente ablegen](dokumente-ablegen.md) | **Eingang › Verarbeiten** |
| [Regeln für den Eingang](eingang-regeln.md) | **Eingang › Regeln** |
| [Eingang einrichten](eingang-einrichten.md) | **Eingang › Konfiguration** und **KI › Verwendungen** |

Unter **Eingang › Verarbeiten** siehst du, was noch offen ist. Entferne den Filter **Offen** in der Suche, dann findest du alles, was je eingegangen ist, auch Abgelegtes. Angebundene Programme und KI-Assistenten arbeiten über die [atrion API](../../../api/index.md) und [MCP](../../../mcp/index.md) mit demselben Eingang und denselben Rechten.

## Woran atrion das Mandat erkennt

| Im Dokument steht | atrion findet |
|---|---|
| Adresse, Nummer der Liegenschaft oder EGID | die Liegenschaft und ihr Mandat |
| Nummer des Mandats, allein, nach dem Wort Mandat oder neben dem Namen dieses Mandats | das Mandat |
| IBAN, Kontonummer, UID oder E-Mail-Adresse des Eigentümers | das Mandat, wenn die Angabe beim Kontakt erfasst ist |
| Name des Eigentümers, auch in anderer Reihenfolge | das Mandat; eine Person prüft es |
| Konto oder Kundennummer aus einem früheren Dokument | das Mandat, bei dem du das frühere Dokument abgelegt hast |

Führt eine Nummer zu mehreren Mandaten, sagt sie nichts mehr, und du wählst selbst. Eine andere Zahl im Text, zum Beispiel eine Postleitzahl, hält atrion nicht für die Nummer eines Mandats. Führen Nummer und Name zu verschiedenen Mandaten, entscheidet eine Person.

## Einstellungen

| Einstellung | Wo | Am Anfang |
|---|---|---|
| Provider, Modell und Aufrufe pro Tag | **KI › Verwendungen**, **Dokumente erkennen** | kein Provider: du füllst die Angaben selbst aus |
| Scans und Fotos lesen | **KI › Verwendungen**, **Scans und Fotos lesen** | kein Provider: atrion liest sie auf deinem Server |
| Adresse für E-Mails und Scanner | **Eingang › Konfiguration** | leer: es kommen keine E-Mails an |
| Automatisch ablegen, Aufgabe für eine Person | **Eingang › Regeln** | **Immer prüfen**, keine Aufgabe |

## Rechte

| Aufgabe | atrion Eingang: Ablegen | atrion Administrator |
|---|---|---|
| Eingang sehen, Dokumente ablegen, zurücknehmen und verwerfen | ja | nur mit der Rolle **atrion Eingang: Ablegen** |
| Regeln ansehen | ja | nur mit der Rolle **atrion Eingang: Ablegen** |
| Regeln ändern | nein | nur mit der Rolle **atrion Eingang: Ablegen** |

Ein Dokument im Eingang gehört noch zu keinem Mandat. Darum sieht es nur, wer die Rolle **atrion Eingang: Ablegen** hat, auch in der App **Dokumente** und in der Suche. Diese Personen sehen alle Dokumente im Eingang; gib die Rolle nur, wer die Post der ganzen Verwaltung bearbeiten darf. Nach dem Ablegen gelten die Rechte des Mandats: Wer das Mandat sieht, sieht das Dokument, alle anderen nicht.

## Datenschutz

Eingehende Dokumente enthalten Personendaten. atrion geht so damit um:

- **Lesen auf dem eigenen Server.** Texterkennung und Vergleich mit den Stammdaten laufen auf deinem Server. Dabei verlässt nichts atrion. Nur wenn du für **Scans und Fotos lesen** einen Provider wählst, liest er die Scans und Fotos.
- **KI nur mit deiner Freigabe.** Einen KI-Provider fragt atrion erst, wenn du ihn unter **KI › Verwendungen** für **Dokumente erkennen** wählst und er für Personendaten freigegeben ist. Ein Provider, den du nur für andere Verwendungen brauchst, erhält keine Dokumente. Gib einen Provider nur frei, wenn du mit ihm einen Vertrag zur Auftragsbearbeitung hast.
- **Was der Provider erhält.** Den Text des Dokuments und die Liste der Dokumentarten. Deine Stammdaten schickt atrion nicht. Die Datei selbst erhält nur der Provider, den du für **Scans und Fotos lesen** gewählt hast.
- **Was atrion festhält.** Der **Token-Verbrauch** zeigt je Aufruf Zeitpunkt, Modell, Anzahl Tokens und Dauer. Frage und Antwort speichert atrion dort nicht.
- **Was atrion sich merkt.** Zu jedem Dokument im Eingang speichert atrion das Konto und die Kundennummer, die darin stehen. Damit findet es bei späteren Dokumenten das Mandat.
- **Verworfenes.** Ein verworfenes Dokument liegt im Papierkorb der App **Dokumente** und wird dort nach der eingestellten Frist gelöscht.

Ein Text in einem Dokument kann atrion nichts befehlen: Die KI liest nur und führt nichts aus. Übernommen wird nur, was wörtlich im Dokument steht.
