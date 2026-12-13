---
modul: atrion_precheck
version: 20.0.1.0.0
quelle: 686f89550f82205ea5e2122d05660f47bec2951f
---

# Atrion Pre-check

Prüft, ob eine Odoo-Instanz alles hat, was Atrion braucht, und sagt, was fehlt. Erster Schritt der [Einrichtung](../einrichtung/index.md).

## Zweck

Bevor Atrion installiert wird, zeigt der Pre-check je Punkt grün (in Ordnung), gelb (Warnung) oder rot (blockiert Atrion) und was zu tun ist.

| Bereich | Geprüft | Fehlt es |
|---|---|---|
| Odoo | Serie 20.0 und Enterprise-Edition | rot |
| Module | Alle Odoo-Module, auf die Atrion baut, dazu `audit_trail`, `ai` und `ai_mcp`: installiert, verfügbar oder nicht vorhanden | rot |
| Python und Programme | Abhängigkeiten dieser Module; `markdown2` | rot; `markdown2` gelb |
| Datenbank | PostgreSQL 19 oder neuer; Datenbankrolle `audit_eigentuemer` für das Audit | rot |
| PDF | Die PDF-Engine antwortet (QR-Rechnungen und Briefe sind PDF) | rot |
| Sprachen und Firma | Deutsch, Französisch, Italienisch und Englisch aktiv; Hauptfirma in der Schweiz mit CHF | gelb |

## Installation

Unter **Apps** nach *Atrion Pre-check* suchen und installieren. Das Modul hängt nur an `base` und `web` und lässt sich auf jeder Odoo-20-Datenbank installieren.

## Funktionen

| Funktion | Wo |
|---|---|
| Bericht ansehen | **Einstellungen › Atrion Pre-check** |
| Erneut prüfen | Knopf **Run again** im Bericht |
| Prüfung auf der Kommandozeile | `odoo atrion_precheck -d <datenbank>`, auch ohne installiertes Modul |

## Einstellungen

Keine.

## Rechte

| Gruppe | Darf |
|---|---|
| Administration (`base.group_system`) | Bericht öffnen und erneut prüfen |

Andere Personen sehen den Menüpunkt nicht.

## Technik

| Teil | Inhalt |
|---|---|
| Modelle | `atrion.precheck` (ein Lauf), `atrion.precheck.line` (ein Prüfpunkt) |
| Prüfungen | `checks.py`, Pflichtmodule in `REQUIRED_MODULES` aus dem Konzept *10 · Odoo-Module* |
| Kommandozeile | `odoo atrion_precheck -d <datenbank> [--json]`; Exit-Code 1, wenn eine Prüfung rot ist |
| Abhängigkeiten | `base`, `web` |
