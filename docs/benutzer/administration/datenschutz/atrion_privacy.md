---
modul: atrion_privacy
version: 20.0.1.0.1
quelle: f191fce9
description: "Die App Datenschutz von atrion: Auskunft über alle Daten einer Person, Register der Begehren mit Frist, Adress- und Geburtstagsliste."
---

# App Datenschutz

Auskunft für betroffene Personen nach Art. 25 des Datenschutzgesetzes, dazu Adress- und Geburtstagsliste.

## Zweck

Jede Person darf erfahren, welche Daten du über sie bearbeitest. Die App stellt sie auf Knopfdruck zusammen, legt die Auskunft ab und hält fest, wann das Begehren eingegangen ist und bis wann du antwortest.

## Installation

Die App gehört zu jeder Installation von atrion, du installierst sie nicht einzeln. Sie baut auf der App [Dokumente](../../verwaltung/dokumente/atrion_documents.md) und der [API](../../../api/index.md) auf.

## Funktionen

| Funktion | Wo |
|---|---|
| [Auskunft erteilen](auskunft-erteilen.md) | **Verwaltung › Kontakte › Datenschutz** |
| [Kontakt anonymisieren](kontakt-anonymisieren.md) | Begehren mit der Art Löschung |
| [Adress- und Geburtstagsliste](adress-und-geburtstagsliste.md) | **Verwaltung › Kontakte › Adressliste** und **Geburtstagsliste** |

## Einstellungen

Unter [**Verwaltung › Einstellungen**](../../verwaltung/atrion_settings.md) trägst du den Link zu deiner **Datenschutzerklärung** ein. Er steht in jeder Auskunft. Ein Mandat kann einen eigenen Link haben: Dann nennt die Auskunft ihn beim Rechtsträger dieses Mandats.

## Rechte

Die Auskunft enthält alles, was atrion über eine Person weiss. Darum hat sie ein eigenes Recht, **atrion Datenschutz: Export**.

| Aufgabe | Recht |
|---|---|
| Begehren erfassen, Auskunft erstellen und ansehen | **atrion Datenschutz: Export** |
| Register der Begehren ansehen | **atrion Administrator** |
| Fehlerfassung löschen, solange keine Auskunft erstellt ist | **atrion Administrator** |
| Adressliste erstellen | **atrion User** |
| Geburtstagsliste erstellen | Recht auf geschützte Personendaten |
