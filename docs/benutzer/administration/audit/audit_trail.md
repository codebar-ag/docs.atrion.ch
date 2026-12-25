---
modul: audit_trail
version: 20.0.1.9.1
quelle: 7b7a11a
description: "Die App Audit: unveränderliches Protokoll aller Änderungen, Anmeldungen und Zugriffe in atrion, mit Auszügen und Integritätsprüfung."
---

# Audit

Ein unveränderliches Protokoll: wer in atrion was angesehen, getan und geändert hat.

## Zweck

Das Audit beantwortet Fragen von Revision, Eigentümerschaft und Datenschutz: Wer hat diesen Wert geändert? Wer hat sich wann angemeldet? Welche Daten über eine Person sind gespeichert? Jede Änderung steht mit altem und neuem Wert drin, mit dem Weg, auf dem sie kam (Oberfläche, API, MCP oder geplante Aktion), dazu Anmeldungen, Sicherheits- und Geschäftsereignisse, die Aufrufe über die Schnittstellen und Lesezugriffe auf sensible Daten (ohne Feldwerte). Das Audit ist zugleich das Protokoll der anderen Apps: Die Aufrufe der Apps **API** und **MCP** und der Reiter **Verlauf** in jedem Datensatz von atrion kommen von hier. Einträge werden nie gelöscht, sind miteinander verkettet und werden täglich mit einem unabhängigen Zeitstempel verankert. Passwörter und andere Geheimnisse speichert das Audit nie.

## Installation

Unter **Apps** nach *Audit* suchen und installieren. Die Vorprüfung installiert es als erstes Modul, damit jede weitere Installation protokolliert ist. Die Datenbank braucht PostgreSQL 14 oder neuer und eine eigene Datenbankrolle für das Audit; beides prüft die Vorprüfung. Verbindet sich Odoo mit vollen Datenbankrechten, richtet die Installation die Rolle selbst ein, sonst erledigt das dein Hosting-Partner.

## Funktionen

| Funktion | Wo |
|---|---|
| [Audit-Übersicht](audit-dashboard.md) | **Administration › Überwachung › Audit › Übersicht** |
| [Änderungen nachvollziehen](aenderungen-nachvollziehen.md) | **Administration › Überwachung › Audit › Protokolle**, alle Einträge in einer Liste |
| [Audit-Auszug für eine Person](audit-auszug-person.md) | **Administration › Überwachung › Audit › Berichte › Audit-Auszug Person** |
| [Integrität prüfen](integritaet-pruefen.md) | **Administration › Überwachung › Audit › Integrität** |
| [Audit einstellen](audit-einstellungen.md) | **Administration › Überwachung › Audit › Konfiguration** |

Unter **Berichte** gibt es ausserdem die **Ankerliste** und, für **Audit: Administrieren**, **JSON Lines exportieren** für die Archivierung.

## Einstellungen

Unter **Administration › Überwachung › Audit › Konfiguration › Einstellungen** legst du fest, was protokolliert wird: Änderungen, Anmeldungen, der Umfang in der Oberfläche, Aufrufe über API und MCP, Läufe geplanter Aktionen und sensible Lesezugriffe, und was davon ausgenommen ist. Dazu kommen die Maskierung sensibler Daten, die Aufbewahrung und der Zeitstempeldienst für die Tagesanker. Unter **Administration › Überwachung › Audit › Konfiguration › Regeln** stehen die Regeln, was ausgenommen oder maskiert wird; die Regeln mit der Quelle **Im Code** bringt atrion mit und sie lassen sich nicht ändern. Jede Änderung dieser Einstellungen ist selbst ein kritisches Ereignis im Protokoll.

## Rechte

| Recht | Darf |
|---|---|
| **Audit: Lesen** | Übersicht, das ganze Protokoll, Berichte, Tagesanker und Prüfungen ansehen |
| **Audit: Administrieren** | zusätzlich Einstellungen und Regeln, Warteschlange, Integritätsprüfung und Export |

Das Konto der Administration hat **Audit: Administrieren** von Anfang an und sieht das Audit unter **Administration › Überwachung**; ohne atrion ist es eine eigene App auf der Startseite. Für alle anderen vergibst du die Rechte einzeln; sie sind bewusst nicht Teil von **atrion Administrator**. Ausnahme: **atrion Administrator** sieht die Aufrufe über REST und MCP und die Verbindungen von **API** und **MCP**. Den Reiter **Verlauf** eines Datensatzes sieht jede Person, die den Datensatz sieht, mit den Feldern, die sie lesen darf. Niemand kann Einträge ändern oder löschen.
