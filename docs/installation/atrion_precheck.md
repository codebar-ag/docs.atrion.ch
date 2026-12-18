---
modul: atrion_precheck
version: 20.0.1.0.0
quelle: 98b52c1
description: "atrion-App Pre-check: Prüft, ob eine Odoo-Datenbank alles hat, was atrion braucht, und zeigt, was noch fehlt."
---

# atrion Pre-check

Prüft, ob eine Odoo-Datenbank alles hat, was atrion braucht, und zeigt, was noch fehlt. Der Pre-check ist der erste Schritt, wenn du [atrion einrichtest](index.md).

## Zweck

Bevor du atrion installierst, siehst du auf einen Blick, ob die Datenbank bereit ist. Jeder Punkt ist grün, gelb oder rot, und bei jedem steht, was zu tun ist.

<figure class="atrion-abbildung" markdown="0">
--8<-- "precheck-ampel.svg"
</figure>

Geprüft werden unter anderem:

| Bereich | Was geprüft wird |
|---|---|
| Odoo | Version und Edition |
| Module | Alle Odoo-Module, die atrion braucht, auch [Ortschaften und Gemeinden](../benutzer/stammdaten/l10n_ch_locality.md) und den [Bankenstamm](../benutzer/stammdaten/l10n_ch_bank_master.md) |
| Datenbank | Version, die Erweiterung pgvector für die KI-Funktionen und Rechte für das Änderungsprotokoll |
| PDF-Dokumente | Ob Briefe und QR-Rechnungen erstellt werden können |
| Lokalisierung | Deutsch, Französisch, Italienisch und Englisch; Firma in der Schweiz mit Franken; ob Postleitzahlen, Gemeinden und Bankenstamm geladen und höchstens 45 Tage alt sind (sonst eine Warnung) |
| Sicherheit | Zwei-Faktor-Anmeldung Pflicht, Registrieren nur auf Einladung, Datenbankverwaltung aus (`list_db`), Standard-Administrator archiviert, kein Mail-Alias offen für alle. Hier gibt es nur Warnungen; sie halten die Installation nie auf |

## Installation

Unter **Apps** nach *atrion Pre-check* suchen und installieren. Die App funktioniert auf jeder Odoo-Datenbank der Version 20. Danach steht auf der Startseite die App **Vorprüfung** mit dem dunklen atrion-Symbol.

## Funktionen

| Funktion | Wo |
|---|---|
| [Bericht ansehen](vorpruefung.md) | App **Vorprüfung** auf der Startseite |
| Nach einer Änderung erneut prüfen | Knopf **Erneut prüfen** im Bericht |
| Fehlende Module installieren | Knopf **Fehlende Module installieren** im Bericht; das Audit kommt immer zuerst |

## Einstellungen

Keine.

## Rechte

Nur die Administration sieht die App **Vorprüfung**. Für alle anderen ist sie ausgeblendet.
