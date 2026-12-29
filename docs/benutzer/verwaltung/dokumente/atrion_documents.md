---
modul: atrion_documents
version: 20.0.1.0.1
quelle: c1411919
description: "atrion Dokumente: Dokumente der Mandate ablegen, überall wiederfinden und aus eigenen Vorlagen als PDF erzeugen."
---

# App Dokumente

Die Dokumente deiner Mandate in Odoo Dokumente: abgelegt mit Dokumentart und Referenz, sichtbar dort, wo du arbeitest, und aus Vorlagen erzeugt.

## Zweck

Verträge, Pläne, Protokolle und Briefe gehören zu einem Mandat, einer Liegenschaft, einem Gebäude, einem Objekt oder einer Partei. Die App legt sie dort ab, zeigt sie an jedem dieser Orte und erstellt eigene Dokumente aus Vorlagen.

## Installation

Die App gehört zu jeder Installation von atrion, du installierst sie nicht einzeln. Darum hat jedes Mandat und jede Liegenschaft einen eigenen Ordner; du musst keinen anlegen. Für das PDF braucht der Server das Programm WeasyPrint; das richtet dein Hosting-Partner ein, und die Vorprüfung zeigt, ob es da ist.

## Funktionen

| Funktion | Wo |
|---|---|
| [Dokumente hinzufügen](dokumente-hinzufuegen.md) | Reiter **Dokumente** in Mandat, Liegenschaft, Gebäude, Objekt und Partei |
| [Dokumente finden](dokumente-finden.md) | Reiter **Dokumente** und **Dokument suchen** in der oberen Leiste |
| [Fehlende Dokumente](fehlende-dokumente.md) | **Verwaltung › Portfolio › Fehlende Dokumente**, **Übersicht** und Reiter **Dokumente** |
| [Dokument erzeugen](dokument-erzeugen.md) | Knopf **Erzeugen** im Reiter **Dokumente** |
| [Dokumentvorlagen](dokumentvorlagen.md) | App **Dokumente**, **Vorlagen** |
| [Mietvertrag drucken](../mietvertraege/mietvertrag-drucken.md) | Knopf **Mietvertrag drucken** im Mietvertrag |
| [Briefkopf](briefkopf.md) | **Verwaltung › Mandate › Verwaltungen**, Reiter **Briefkopf** |

Angebundene Programme und KI-Assistenten arbeiten über die [atrion API](../../../api/index.md) und [MCP](../../../mcp/index.md) mit denselben Dokumenten und Rechten.

## Einstellungen

Die Dokumentarten stehen unter **Stammdaten › Portfolio › Dokumentarten**, mit der Dauer ihrer Aufbewahrung. Welche Dokumente ein Mandat, eine Liegenschaft oder ein Objekt braucht, legst du daneben unter **Benötigte Dokumente** fest.

Eingehende Dokumente nimmt die App [Eingang](../eingang/atrion_inbox.md) entgegen.

atrion liest den Text jedes Dokuments im Hintergrund, damit die [Suche](dokumente-finden.md) es findet, mit einer Grenze für Grösse und Zeit; bei sehr grossen Dateien kann ein Teil fehlen. Den Text abgelegter Scans und Fotos erkennt es nur, wenn atrion Administrator **Scans und Fotos erkennen** unter [Einstellungen](../atrion_settings.md) einschaltet. Dort steht auch, wie gross eine Datei höchstens sein darf.

## Rechte

Wer ein Mandat sieht, sieht seine Dokumente. Alle anderen erreichen sie nicht, auch nicht über einen Link; darum lassen sich diese Dokumente nicht teilen. Dokumente, die nur zu einer Partei gehören, sieht jede Person mit der Rolle atrion User.

| Aufgabe | atrion User | atrion Administrator |
|---|---|---|
| Dokumente ansehen, hinzufügen, erzeugen und archivieren | ja | ja |
| Vorlagen anlegen und ändern | ja | ja |
| Fehlende Dokumente ansehen und anfordern | ja | ja |
| Benötigte Dokumente festlegen | nein | ja |
| Vorlagen freigeben, Briefkopf einrichten | nein | ja |
