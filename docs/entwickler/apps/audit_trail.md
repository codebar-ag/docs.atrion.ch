---
modul: audit_trail
version: 20.0.1.0.0
quelle: 2032733fd1c444e779f094130a62ba5442ca8133
description: "Die App Audit: unveränderliches Protokoll aller Änderungen, Anmeldungen und Zugriffe in atrion, mit Auszügen und Integritätsprüfung."
---

# Audit

Ein unveränderliches Protokoll: wer in atrion was angesehen, getan und geändert hat.

## Zweck

Das Audit beantwortet Fragen von Revision, Eigentümerschaft und Datenschutz: Wer hat diesen Wert geändert? Wer hat sich wann angemeldet? Welche Daten über eine Person sind gespeichert? Jede Änderung steht mit altem und neuem Wert drin, dazu Anmeldungen, Sicherheits- und Geschäftsereignisse und Lesezugriffe auf sensible Daten (ohne Feldwerte). Einträge werden nie gelöscht, sind miteinander verkettet und werden täglich mit einem unabhängigen Zeitstempel verankert. Passwörter und andere Geheimnisse speichert das Audit nie.

## Installation

Unter **Apps** nach *Audit* suchen und installieren. Die [Vorprüfung](../../benutzer/einrichtung/vorpruefung.md) installiert es als erstes Modul, damit jede weitere Installation protokolliert ist. Die Datenbank braucht PostgreSQL 14 oder neuer und eine eigene Datenbankrolle für das Audit; beides prüft die Vorprüfung. Verbindet sich Odoo mit vollen Datenbankrechten, richtet die Installation die Rolle selbst ein, sonst erledigt das dein Hosting-Partner.

## Funktionen

| Funktion | Wo |
|---|---|
| [Audit-Dashboard](../../benutzer/administration/audit/audit-dashboard.md) | **Audit › Dashboard** |
| [Änderungen nachvollziehen](../../benutzer/administration/audit/aenderungen-nachvollziehen.md) | **Audit › Protokolle** |
| [Audit-Auszug für eine Person](../../benutzer/administration/audit/audit-auszug-person.md) | **Audit › Berichte › Audit-Auszug Person** |
| [Integrität prüfen](../../benutzer/administration/audit/integritaet-pruefen.md) | **Audit › Integrität** |
| [Audit einstellen](../../benutzer/administration/audit/audit-einstellungen.md) | **Audit › Konfiguration** |

Unter **Berichte** gibt es ausserdem die **Ankerliste** und, für **Audit: Administrieren**, den **Export JSON Lines** für die Archivierung.

## Einstellungen

Unter **Audit › Konfiguration › Einstellungen** legst du fest, was protokolliert wird: Änderungen, Anmeldungen, der Umfang in der Oberfläche, Aufrufe über API und MCP, Läufe geplanter Aktionen und sensible Lesezugriffe, und was davon ausgenommen ist. Jede Änderung dieser Einstellungen ist selbst ein kritisches Ereignis im Protokoll.

## Rechte

| Recht | Darf |
|---|---|
| **Audit: Lesen** | Dashboard, das ganze Protokoll, Berichte, Tagesanker und Prüfungen ansehen |
| **Audit: Administrieren** | zusätzlich Einstellungen und Regeln, Warteschlange, Partitionen, Integritätsprüfung und Export |

Das Konto der Administration hat **Audit: Lesen** von Anfang an und sieht die App **Audit** auf der Startseite. Für alle anderen vergibst du die Rechte einzeln; sie sind bewusst nicht Teil von **atrion Administrator**. Niemand kann Einträge ändern oder löschen.
