---
modul: atrion_contracts
version: 20.0.1.0.0
quelle: 65ef1558
description: "Die App Mietverträge von atrion: ein Vertrag je Objekt mit Mietpartei, Konditionen, verknüpften Verträgen und Bürgschaften."
---

# App Mietverträge

Mietverträge vom Entwurf an, mit Mietpartei, Konditionen, Bürgschaft und verknüpften Verträgen.

## Zweck

Die App führt jeden Mietvertrag eines Mandats mit allem, was dazugehört. Kein Objekt hat zwei Mietverträge zur gleichen Zeit, und die Geschichte bleibt nachvollziehbar.

## Installation

Die App kommt mit [atrion](../atrion.md), du installierst sie nicht einzeln.

## Funktionen

| Funktion | Wo |
|---|---|
| [Mietvertrag erfassen](mietvertrag-erfassen.md) | **Verwaltung › Mietverträge › Mietvertrag erfassen** |
| [Mietpartei und Bürgschaft](mietpartei.md) | Reiter **Mietpartei** im Mietvertrag |
| [Mietzins](mietzins.md) | Reiter **Mietzins** im Mietvertrag, **Verwaltung › Mietverträge › Vertragsmietzinse** |
| [Mietzinsbasis](mietzinsbasis.md) | Beim Mietzins, **Verwaltung › Mietverträge › Mietzinsbasen** |
| [Kaution](kaution.md) | Reiter **Kaution** im Mietvertrag, **Verwaltung › Mietverträge › Kautionen** |
| [MWST-Option](mwst-option.md) | Reiter **Konditionen** im Mietvertrag, Reiter **Finanzen** der Liegenschaft |
| [Mietvertrag kündigen](mietvertrag-kuendigen.md) | Knopf **Kündigen** im Mietvertrag |
| [Verträge an die nächste Bewirtschaftung übergeben](../bestand/index.md#liegenschaft-beenden) | Beim Beenden der Liegenschaft oder des Mandats, Filter **Bewirtschaftung übergeben** |
| [Mieterspiegel](mieterspiegel.md) | **Verwaltung › Mietverträge › Mieterspiegel**, Knopf an Mandat und Liegenschaft |
| [Mietvertrag drucken](mietvertrag-drucken.md) | Knopf **Mietvertrag drucken** im Mietvertrag |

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
| Einen selbst erfassten Entwurf verwerfen | ja | ja |
| Mietzins, Wechsel der Mietpartei und Bürgschaft korrigieren, mit Notiz | ja | ja |
| Mietverträge an die nächste Bewirtschaftung übergeben | nein | ja |
| Mietverträge archivieren, Fehlerfassung löschen | nein | ja |
