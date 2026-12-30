---
modul: audit_trail
version: 20.0.1.19.0
quelle: f191fce9
description: "Die App Audit: unveränderliches Protokoll aller Änderungen, Anmeldungen und Zugriffe in atrion, mit Auszügen und Integritätsprüfung."
---

# Audit

Ein unveränderliches Protokoll: wer in atrion was angesehen, getan und geändert hat.

## Zweck

Das Audit beantwortet Fragen von Revision, Eigentümerschaft und Datenschutz: Wer hat diesen Wert geändert? Wer hat sich wann angemeldet? Welche Daten über eine Person sind gespeichert? Jede Änderung steht mit altem und neuem Wert drin, mit dem Weg, auf dem sie kam (Oberfläche, API, MCP oder geplante Aktion), dazu Anmeldungen, Sicherheits- und Geschäftsereignisse, die Aufrufe über die Schnittstellen und Lesezugriffe auf sensible Daten (ohne Feldwerte). Das Audit ist zugleich das Protokoll der anderen Apps: Die Aufrufe der Apps **API** und **MCP** und der Reiter **Verlauf** in jedem Datensatz von atrion kommen von hier. Einträge werden nie geändert und nie gelöscht, auch nicht nach einer Frist. Sie sind miteinander verkettet und werden täglich verankert, mit einem unabhängigen Zeitstempel, sobald ein Zeitstempeldienst eingerichtet ist. Passwörter und andere Geheimnisse speichert das Audit nie.

## Installation

Das Audit gehört zu jeder Installation von atrion, du installierst es nicht einzeln. Die Vorprüfung installiert es als erstes Modul, damit jede weitere Installation protokolliert ist. Die Datenbank braucht PostgreSQL 19 oder neuer und eine eigene Datenbankrolle für das Audit; beides prüft die Vorprüfung. Verbindet sich Odoo mit vollen Datenbankrechten, richtet die Installation die Rolle selbst ein, sonst erledigt das dein Hosting-Partner.

Im Betrieb arbeitet Odoo mit einer zweiten Rolle, die das Protokoll nur lesen und ergänzen darf. Dein Hosting-Partner nennt sie in der `odoo.conf` im Abschnitt `[audit_trail]` als `app_role`. Die Vorprüfung vergleicht, was diese Rolle am Protokoll wirklich darf, mit dem, was vorgesehen ist, und meldet jeden Unterschied.

## Funktionen

| Funktion | Wo |
|---|---|
| [Audit-Übersicht](audit-dashboard.md) | **Audit › Übersicht** |
| [Änderungen nachvollziehen](aenderungen-nachvollziehen.md) | **Audit › Protokolle**, alle Einträge in einer Liste |
| [Audit-Auszug für eine Person](audit-auszug-person.md) | **Audit › Berichte › Audit-Auszug Person** |
| [Integrität prüfen](integritaet-pruefen.md) | **Audit › Integrität** |
| [Audit einstellen](audit-einstellungen.md) | **Audit › Konfiguration** |

Unter **Berichte** gibt es ausserdem die **Ankerliste** und, für **Audit: Administrieren**, **JSON Lines exportieren** für die Archivierung.

Was im Protokoll steht und was nicht:

- **Änderung und Eintrag gehören zusammen.** Beide werden in einem Schritt gespeichert. Was nicht gespeichert wurde, hinterlässt weder eine Änderung noch ein Geschäftsereignis, zum Beispiel ein Probelauf oder ein fehlgeschlagener Eintrag eines Sammelaufrufs. Der Aufruf selbst steht trotzdem im Protokoll, ein Probelauf mit dem Zusatz «(Probelauf)».
- **Ohne Eintrag keine Änderung am Zugang.** Kann das Audit nicht schreiben, lehnt atrion Änderungen an Benutzern, Rechten, Schlüsseln, Firmen, API-Clients, OAuth-Clients, verbundenen Apps und KI-Providern ab: «Nicht gespeichert: Diese Änderung muss protokolliert werden, und das Audit-Protokoll konnte nicht geschrieben werden.» Bei allen anderen Änderungen steht dann das kritische Ereignis **Protokolleinträge verloren** im Protokoll.
- **Ereignisse nennen Datensätze mit ihrer Nummer** oder ihrem Namen, zum Beispiel der Nummer des Mandats, nie mit einer internen Datenbanknummer.
- **Dateien** stehen mit Name, Grösse und Prüfsumme im Protokoll, nicht mit ihrem Inhalt. Beim Export und bei einem Auszug nennt das Ereignis die Prüfsumme (SHA-256) der Datei. So weist du nach, welche Datei herausging.
- **Fehlgeschlagene Anmeldungen** mit einem unbekannten Login zeigen statt des Logins einen Fingerabdruck, denn jemand könnte dort sein Passwort eingetippt haben.

## Einstellungen

Unter **Audit › Konfiguration › Einstellungen** legst du fest, was protokolliert wird: Änderungen, Anmeldungen, der Umfang in der Oberfläche, Aufrufe über API und MCP, Läufe geplanter Aktionen und sensible Lesezugriffe, und was davon ausgenommen ist. Dazu kommen die Maskierung sensibler Daten, die Grösse des Protokolls und der Zeitstempeldienst für die Tagesanker. Unter **Audit › Konfiguration › Regeln** stehen die Regeln, was ausgenommen oder maskiert wird; die Regeln mit der Quelle **Im Code** bringt atrion mit und sie lassen sich nicht ändern. Sie sagen in Worten, worauf sie wirken, zum Beispiel «Jedes Feld, das seinen Wert als Punkte zeigt». Jede Änderung dieser Einstellungen ist selbst ein kritisches Ereignis im Protokoll.

Drei Angaben setzt dein Hosting-Partner auf dem Server, im Abschnitt `[audit_trail]` der `odoo.conf`. In atrion kann sie niemand ändern:

| Angabe | Bedeutung |
|---|---|
| `app_role` | Die Datenbankrolle, mit der Odoo im Betrieb arbeitet |
| `tsa_trust` | Datei mit dem Zertifikat des Zeitstempeldienstes. Ohne sie holt atrion keine Zeitstempel, und vorhandene gelten als Abweichung |
| `anchor_export` | Datei ausserhalb der Datenbank, in die atrion jeden Tagesanker schreibt. Die Integritätsprüfung vergleicht das Protokoll mit ihr |

## Rechte

| Recht | Darf |
|---|---|
| **Audit: Lesend** | Übersicht, das ganze Protokoll, Berichte, Tagesanker und Prüfungen ansehen |
| **Audit: Administrieren** | zusätzlich Regeln, Warteschlange, Integritätsprüfung, Export und Einstellungen; die Zugangsdaten des Zeitstempeldienstes nur, wenn die Person auch **Administrator der Einstellungen** ist |

Das Konto der Administration hat **Audit: Administrieren** von Anfang an und sieht die App **Audit** auf der Startseite. Für alle anderen vergibst du die Rechte einzeln; sie sind bewusst nicht Teil von **atrion Administrator**. Ausnahme: **atrion Administrator** sieht die Aufrufe über REST und MCP und die Verbindungen der Apps **API** und **MCP**. Den Reiter **Verlauf** eines Datensatzes sieht jede Person, die den Datensatz sieht, mit den Feldern, die sie lesen darf. Von manchen Sicherheits- und Systemereignissen zeigt er ohne **Audit: Lesend** nur die Art, und bei Benutzern, API-Clients, OAuth-Clients, verbundenen Apps und KI-Providern sieht ihn nur, wer **Audit: Lesend** hat. Niemand kann Einträge ändern oder löschen.
