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
| 3 atrion | Die App [atrion](../benutzer/verwaltung/atrion.md) installieren. Sie bringt ihre Bereiche als eigene Module mit: Grundlage, Einstellungen, Stammdaten, Kontakte und Parteien, Mandate, Portfolio, Mietverträge, Datenqualität und die Verbindung zur Buchhaltung von Odoo. | Auf der Startseite erscheinen **Verwaltung**, **Datenqualität**, **Stammdaten** und **Berechtigungen**, und du kannst die ersten Mandate erfassen. |
| 4 Übrige Apps | Die übrigen Apps von atrion installieren: [atrion API](../api/atrion_api.md), [KI](../benutzer/administration/ki/atrion_ai.md), [Kai](../benutzer/kai/atrion_kai.md), [Dokumente](../benutzer/verwaltung/dokumente/atrion_documents.md), [Formulare zum Anfangsmietzins](../benutzer/verwaltung/mietvertraege/atrion_lease_forms.md), [Eingang](../benutzer/verwaltung/eingang/atrion_inbox.md) und [Datenschutz](../benutzer/administration/datenschutz/atrion_privacy.md). | Auf der Startseite erscheinen API, MCP, KI und Kai, in der App **Verwaltung** die Dokumente, der Eingang und der Datenschutz. |

atrion läuft immer auf **Odoo Enterprise mit der Buchhaltung**; ohne sie bleibt die Vorprüfung rot, und atrion installiert sich nicht. Meist erledigt dein Hosting-Partner alle vier Schritte in einem Zug, mit dem Befehl `odoo atrion_setup --install`. Die [Vorprüfung](vorpruefung.md) führt dich durch, wenn du von Hand installierst.

## So liest du den Bericht

<figure class="atrion-abbildung" markdown="0">
--8<-- "precheck-ampel.svg"
</figure>

Einige Punkte kann nur dein Hosting-Partner erledigen, zum Beispiel die Version der Datenbank, die Erweiterung pgvector für die KI-Funktionen oder den Dienst, der PDF-Dokumente erstellt. Der Bericht sagt bei jedem Punkt, was zu tun ist.

## Gut zu wissen

- **Änderungen sind von Anfang an nachvollziehbar.** Als erstes zusätzliches Modul wird das Änderungsprotokoll installiert. Damit ist auch jede weitere Installation protokolliert.
- **Du kannst jeden Schritt wiederholen.** atrion legt dabei nichts doppelt an.
