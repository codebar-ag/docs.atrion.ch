---
modul: atrion
version: 20.0.1.0.0
quelle: 2032733fd1c444e779f094130a62ba5442ca8133
description: "Die App atrion: Mandate, Parteien, Kontakte, Verwaltungen und Stammdaten der Liegenschaftsverwaltung auf Odoo."
---

# atrion

Das Herz der Liegenschaftsverwaltung: Mandate, die Kontakte und Parteien, denen sie gehören, und die Organisation deiner Verwaltung.

## Zweck

Mit atrion führst du die Mandate deiner Verwaltung vom Entwurf bis zum Archiv, mit dem Rechtsträger, der Verwaltung und jedem Statuswechsel im Verlauf. Kontakte sind Personen und Firmen mit Schweizer Adresse, Anrede, Kommunikation und Bankkonten. Parteien fassen Kontakte zusammen, zum Beispiel ein Ehepaar oder eine Erbengemeinschaft, mit Rolle und Anteil jedes Mitglieds.

| App auf der Startseite | Was darin steht |
|---|---|
| **atrion** | Mandate, Parteien, Kontakte und Verwaltungen |
| **Stammdaten** | Die Auswahllisten für Kontakte, Mandate und Parteien, alphabetisch geordnet |

## Installation

Unter **Apps** nach *atrion* suchen und installieren. Vorher muss die [Vorprüfung](../../benutzer/einrichtung/vorpruefung.md) ganz grün sein: atrion prüft das bei der Installation selbst und installiert sich nicht, solange ein Punkt rot ist. Es ist Schritt 3 der [Einrichtung](../../benutzer/einrichtung/index.md) und braucht unter anderem das [Audit](audit_trail.md) und [Firma oder Person](partner_company_manual.md).

## Funktionen

| Funktion | Wo |
|---|---|
| [Mandate finden](../../benutzer/verwaltung/mandate/mandate-finden.md) | **atrion › Mandate** |
| [Mandat anlegen](../../benutzer/verwaltung/mandate/mandat-anlegen.md) | **atrion › Mandate › Neu** |
| [Mandat aktivieren](../../benutzer/verwaltung/mandate/mandat-aktivieren.md) | Knopf **Aktivieren** im Mandat |
| [Mandat kündigen](../../benutzer/verwaltung/mandate/mandat-kuendigen.md) | Knöpfe **Kündigen** und **Kündigung zurücknehmen** im Mandat |
| [Mandat archivieren](../../benutzer/verwaltung/mandate/mandat-archivieren.md) | Knöpfe **Archivieren** und **Reaktivieren** im Mandat |
| [Kontakt anlegen](../../benutzer/verwaltung/kontakte-und-parteien/kontakt-anlegen.md) | **atrion › Kontakte › Neu** |
| [Kontakt ansehen](../../benutzer/verwaltung/kontakte-und-parteien/kontakt-ansehen.md) | **atrion › Kontakte** |
| [Kontakt pflegen](../../benutzer/verwaltung/kontakte-und-parteien/kontakt-pflegen.md) | **atrion › Kontakte**, Reiter **Kommunikation** und **Adressen** |
| [Partei erfassen](../../benutzer/verwaltung/kontakte-und-parteien/partei-anlegen.md) | **atrion › Parteien › Neu** |
| [Parteien ansehen](../../benutzer/verwaltung/kontakte-und-parteien/parteien.md) | **atrion › Parteien** |
| [Verwaltungen](../../benutzer/verwaltung/organisation/verwaltungen.md) | **atrion › Verwaltung** |
| [Verwaltung anlegen](../../benutzer/verwaltung/organisation/verwaltung-anlegen.md) | **atrion › Verwaltung › Neu** |
| [Stammdaten im Überblick](../../benutzer/stammdaten/stammdaten-uebersicht.md) | **Stammdaten**, alle Listen |
| [Stammdaten ansehen](../../benutzer/stammdaten/stammdaten-ansehen.md) | **Stammdaten › Kontakte, Mandate, Parteien** |
| [Stammdaten pflegen](../../benutzer/stammdaten/stammdaten-pflegen.md) | **Stammdaten ›** Liste **› Neu** |

Alles, was du in der Oberfläche tust, können angebundene Programme und KI-Assistenten über die [atrion API](../../api/atrion_api.md) ebenso tun, mit denselben Regeln und Rechten.

## Einstellungen

Keine eigenen. Die Firma, die verwaltet, ist die Hauptfirma der Datenbank. Wie lange ein Mandat aufbewahrt wird, steht im Mandat (Standard 10 Jahre).

## Rechte

| Rolle | Darf |
|---|---|
| **atrion User** | Mandate, Parteien und Kontakte ansehen, anlegen und bearbeiten, Stammdaten ansehen |
| **atrion Administrator** | zusätzlich Mandate aktivieren, kündigen, archivieren und reaktivieren, Mitgliedschaften korrigieren, Verwaltungen und Stammdaten pflegen und die Apps **API** und **MCP** nutzen |

Die Rolle setzt du unter [Zugriffsrechte setzen](../../benutzer/administration/zugriffsrechte-setzen.md) im Bereich **atrion**. Persönliche Angaben wie Geburtsdatum oder Nationalität sehen nur Personen mit dem entsprechenden Recht.
