---
modul: atrion_contracts
version: 20.0.1.0.0
quelle: e6a26f5
description: "Die App Mietverträge von atrion: ein Vertrag je Objekt mit Mietpartei, Konditionen, verknüpften Verträgen und Bürgschaften."
---

# App Mietverträge

Mietverträge vom Entwurf an, mit Mietpartei, Konditionen, Bürgschaft und verknüpften Verträgen.

## Zweck

Die App führt jeden Mietvertrag eines Mandats mit allem, was dazugehört. Kein Objekt hat zwei Mietverträge zur gleichen Zeit, und die Geschichte bleibt nachvollziehbar.

## Installation

Installiere sie unter **Apps** mit *atrion Leases*. Sie braucht die App [atrion](../atrion.md).

## Funktionen

| Funktion | Wo |
|---|---|
| [Mietvertrag erfassen](mietvertrag-erfassen.md) | **Verwaltung › Mietverträge** |
| [Mietpartei und Bürgschaft](mietpartei.md) | Reiter **Mietpartei** im Mietvertrag |

Der Knopf **Mietverträge** an Mandat, Liegenschaft, Objekt und Kontakt öffnet die passenden Verträge.

Angebundene Programme und KI-Assistenten arbeiten über die [atrion API](../../../api/index.md) und [MCP](../../../mcp/index.md) mit denselben Verträgen und Rechten.

## Einstellungen

Die App hat keine eigenen Einstellungen. Die Vertragsarten stehen unter **Stammdaten › Portfolio › Vertragsarten**. Die Liste ist gesperrt, weil atrion daraus die Fristen ableitet.

## Rechte

Wer ein Mandat sieht, sieht seine Mietverträge.

| Aufgabe | atrion User | atrion Administrator |
|---|---|---|
| Mietverträge ansehen, erfassen und aktivieren | ja | ja |
| Mietpartei wechseln, Bürgschaften führen | ja | ja |
| Einen Wechsel der Mietpartei korrigieren | nein | ja |
| Mietverträge archivieren, Fehlerfassung löschen | nein | ja |
