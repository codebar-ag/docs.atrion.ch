---
modul: atrion_precheck
version: 20.0.1.0.0
quelle: 686f89550f82205ea5e2122d05660f47bec2951f
description: "Atrion-App Pre-check: Prüft, ob eine Odoo-Datenbank alles hat, was Atrion braucht, und zeigt, was noch fehlt."
---

# Atrion Pre-check

Prüft, ob eine Odoo-Datenbank alles hat, was Atrion braucht, und zeigt, was noch fehlt. Der Pre-check ist der erste Schritt, wenn du [Atrion einrichtest](../einrichtung/index.md).

## Zweck

Bevor du Atrion installierst, siehst du auf einen Blick, ob die Datenbank bereit ist. Jeder Punkt ist grün, gelb oder rot, und bei jedem steht, was zu tun ist.

<figure class="atrion-abbildung" markdown="0">
--8<-- "precheck-ampel.svg"
</figure>

Geprüft werden unter anderem:

| Bereich | Was geprüft wird |
|---|---|
| Odoo | Version und Edition |
| Module | Alle Odoo-Module, die Atrion braucht |
| Datenbank | Version und Rechte für das Änderungsprotokoll |
| PDF-Dokumente | Ob Briefe und QR-Rechnungen erstellt werden können |
| Sprachen und Firma | Deutsch, Französisch, Italienisch und Englisch; Firma in der Schweiz mit Franken |

## Installation

Unter **Apps** nach *Atrion Pre-check* suchen und installieren. Die App funktioniert auf jeder Odoo-Datenbank der Version 20.

## Funktionen

| Funktion | Wo |
|---|---|
| Bericht ansehen | **Einstellungen › Atrion Pre-check** |
| Nach einer Änderung erneut prüfen | Knopf **Run again** im Bericht |

## Einstellungen

Keine.

## Rechte

Nur die Administration sieht den Bericht. Für alle anderen ist der Menüpunkt ausgeblendet.
