---
modul: atrion_precheck
version: 20.0.1.2.0
quelle: 9c678c17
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
| Odoo | Version und Edition: Odoo Enterprise mit der Buchhaltung (Modul `accountant`) ist Pflicht |
| Module | Alle Odoo-Module, die atrion und seine Bereiche (Grundlage, Einstellungen, Stammdaten, Kontakte und Parteien, Mandate, Portfolio, Mietverträge, Datenqualität) brauchen, auch [Ortschaften und Gemeinden](../benutzer/stammdaten/l10n_ch_locality.md), den [Bankenstamm](../benutzer/stammdaten/l10n_ch_bank_master.md) und die Register für ZEFIX und das GWR |
| Datenbank | Version (PostgreSQL 19 oder neuer), die Erweiterung pgvector für die KI-Funktionen und die Rechte für das Änderungsprotokoll: Im Betrieb arbeitet Odoo mit einer eigenen Datenbankrolle, die das Protokoll nur lesen und ergänzen darf; nur die Rolle für Updates darf es verwalten. Kann die Rolle im Betrieb das Protokoll ändern, oder gibt es nur eine Rolle für alles, ist das eine Warnung. Ist das [Audit](../benutzer/administration/audit/audit_trail.md) installiert, vergleicht die Vorprüfung zudem jedes Recht dieser Rolle am Protokoll mit dem vorgesehenen; auch ein Unterschied ist eine Warnung |
| PDF-Dokumente | Ob Briefe und QR-Rechnungen erstellt werden können, und ob atrion den Text von Dokumenten und Scans lesen kann |
| Lokalisierung | Deutsch, Französisch, Italienisch und Englisch; Firma in der Schweiz mit Franken; ob Postleitzahlen, Gemeinden und Bankenstamm geladen und höchstens 45 Tage alt sind (sonst eine Warnung) |
| Sicherheit | Zwei-Faktor-Anmeldung Pflicht, Registrieren nur auf Einladung, Datenbankverwaltung aus (`list_db`), Standard-Administrator archiviert, kein Mail-Alias offen für alle. Hier gibt es nur Warnungen; sie halten die Installation nie auf |

## Installation

Unter **Apps** nach *atrion Pre-check* suchen und installieren. Die App läuft auf jeder Odoo-Datenbank der Version 20 und sagt dir auch dort, wenn Enterprise oder die Buchhaltung fehlt. Danach steht auf der Startseite die App **Vorprüfung** mit dem dunklen atrion-Symbol.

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
