---
description: "Installation von atrion: In vier Schritten wird aus einer Odoo-Datenbank eine atrion-Installation, jeder Schritt ist eine App."
---

# Installation

In vier Schritten wird aus einer Odoo-Datenbank eine atrion-Installation. Jeder Schritt ist eine App, die du in Odoo unter **Apps** installierst. Bevor es weitergeht, prüft atrion, ob alles bereit ist.

<figure class="atrion-abbildung" markdown="0">
--8<-- "einrichtung-ablauf.svg"
</figure>

## Die Schritte

| Schritt | Was du tust | Danach |
|---|---|---|
| 1 Vorprüfung | Die App [atrion Pre-check](atrion_precheck.md) installieren und auf der Startseite die [Vorprüfung](vorpruefung.md) öffnen. | Du siehst, was für atrion noch fehlt. |
| 2 Fehlende Module | Die Module installieren, die der Bericht nennt, zuerst das [Audit](../benutzer/administration/audit/audit_trail.md). | Der Bericht ist ganz grün. |
| 3 atrion | Die App [atrion](../benutzer/verwaltung/atrion.md) installieren. Sie bringt ihre Bereiche als eigene Module mit: Grundlage, Stammdaten, Kontakte und Parteien, Mandate, Portfolio und Datenqualität. | Auf der Startseite erscheinen **Verwaltung**, **Datenqualität**, **Stammdaten** und **Berechtigungen**, und du kannst die ersten Mandate erfassen. |
| 4 API und MCP | Die App [atrion API](../api/atrion_api.md) installieren. | Auf der Startseite erscheinen API und MCP. Andere Programme und KI-Assistenten können mit atrion arbeiten. |

Alle vier Apps stehen bereit. Die [Vorprüfung](vorpruefung.md) führt dich Schritt für Schritt; für die Installation der übrigen Apps folgt hier je eine Anleitung mit Bildern.

## So liest du den Bericht

<figure class="atrion-abbildung" markdown="0">
--8<-- "precheck-ampel.svg"
</figure>

Einige Punkte kann nur dein Hosting-Partner erledigen, zum Beispiel die Version der Datenbank, die Erweiterung pgvector für die KI-Funktionen oder den Dienst, der PDF-Dokumente erstellt. Der Bericht sagt bei jedem Punkt, was zu tun ist.

## Gut zu wissen

- **Änderungen sind von Anfang an nachvollziehbar.** Als erstes zusätzliches Modul wird das Änderungsprotokoll installiert. Damit ist auch jede weitere Installation protokolliert.
- **Du kannst jeden Schritt wiederholen.** atrion legt dabei nichts doppelt an.
