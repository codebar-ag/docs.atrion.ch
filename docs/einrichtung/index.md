---
description: "atrion einrichten: In vier Schritten wird aus einer Odoo-Datenbank eine atrion-Installation, jeder Schritt ist eine App."
---

# atrion einrichten

In vier Schritten wird aus einer Odoo-Datenbank eine atrion-Installation. Jeder Schritt ist eine App, die du in Odoo unter **Apps** installierst. Bevor es weitergeht, prüft atrion, ob alles bereit ist.

<figure class="atrion-abbildung" markdown="0">
--8<-- "einrichtung-ablauf.svg"
</figure>

## Die Schritte

| Schritt | Was du tust | Danach |
|---|---|---|
| 1 Pre-check | Die App [atrion Pre-check](../module/atrion_precheck.md) installieren und unter **Einstellungen › atrion Pre-check** den Bericht öffnen. | Du siehst, was für atrion noch fehlt. |
| 2 Fehlende Module | Die Module installieren, die der Bericht nennt. | Der Bericht ist ganz grün. |
| 3 atrion | Die App atrion installieren. | Im Hauptmenü erscheint atrion, und du kannst die ersten Mandate erfassen. |
| 4 API und MCP | Die App für die Anbindung installieren. | Andere Programme und KI-Assistenten können mit atrion arbeiten. |

Schritt 1 steht heute bereit. Für die Schritte 2 bis 4 folgt hier je eine Anleitung mit Bildern, sobald die Apps verfügbar sind.

## So liest du den Bericht

<figure class="atrion-abbildung" markdown="0">
--8<-- "precheck-ampel.svg"
</figure>

Einige Punkte kann nur dein Hosting-Partner erledigen, zum Beispiel die Version der Datenbank oder den Dienst, der PDF-Dokumente erstellt. Der Bericht sagt bei jedem Punkt, was zu tun ist.

## Gut zu wissen

- **Änderungen sind von Anfang an nachvollziehbar.** Als erstes zusätzliches Modul wird das Änderungsprotokoll installiert. Damit ist auch jede weitere Installation protokolliert.
- **Du kannst jeden Schritt wiederholen.** atrion legt dabei nichts doppelt an.
