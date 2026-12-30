---
modul: l10n_ch_rent_index
version: 20.0.1.33.0
quelle: f191fce9
description: "Referenzzinssatz und Landesindex der Konsumentenpreise in atrion: die amtlichen Zahlen für Mietzinse, mit Erinnerung und Aktualisierung."
---

# App Referenzzinssatz und Landesindex

Die beiden amtlichen Zahlen, auf denen Schweizer Mietzinse beruhen: der hypothekarische Referenzzinssatz und der Landesindex der Konsumentenpreise.

## Zweck

Den **Referenzzinssatz** gibt das Bundesamt für Wohnungswesen (BWO) am ersten Arbeitstag im März, Juni, September und Dezember bekannt; er gilt ab dem Tag danach. Den **Landesindex** veröffentlicht das Bundesamt für Statistik (BFS) jeden Monat. Für jeden Tag kennt atrion den gültigen Satz und den letzten veröffentlichten Index.

## Installation

Wird mit [atrion](../verwaltung/atrion.md) automatisch installiert. Die Referenzzinssätze seit März 2010 und der Landesindex seit Dezember 2025 sind dabei. Für die weiteren Werte muss der Server `dam-api.bfs.admin.ch` erreichen; das richtet dein Hosting-Partner ein. Ohne diesen Zugang bleiben die vorhandenen Werte nutzbar.

## Funktionen

**Stammdaten › Register › Referenzzinssatz** zeigt jeden Satz mit dem Tag, ab dem er gilt.

![Liste der Referenzzinssätze](../../assets/screenshots/l10n_ch_rent_index/01-referenzzinssatz.png)

Nach jeder Bekanntgabe erinnert eine Aktivität den zuständigen Administrator der Einstellungen. Bleibt der Satz gleich, öffnet er den neusten Eintrag und klickt auf **Unverändert bestätigen**; diesen Knopf sieht nur er. Ändert sich der Satz, erfasst ihn **atrion Administrator** oder der Administrator der Einstellungen mit **Neu**: den Satz und **Gültig ab**, spätestens morgen, denn ein Satz gilt ab dem Tag nach der Bekanntgabe. Damit ist auch die Erinnerung erledigt.

**Stammdaten › Register › Landesindex der Konsumentenpreise** zeigt den Index je Monat und Indexbasis. Vergleiche nur Werte derselben Indexbasis; atrion rechnet nicht um.

![Liste des Landesindex](../../assets/screenshots/l10n_ch_rent_index/02-landesindex.png)

Fehlt ein Monat, zum Beispiel weil der Server das BFS nicht erreicht, erfasst ihn **atrion Administrator** oder ein Administrator der Einstellungen mit **Neu**. Das geht nur für einen Monat, der schon begonnen hat. Einen falschen Wert korrigieren sie im Eintrag. Eine Aktualisierung überschreibt ihn nicht, und die Korrektur steht im [Audit](../administration/audit/audit_trail.md). Einträge werden archiviert, nie gelöscht.

Angebundene Programme und KI-Assistenten lesen beide Reihen über die [atrion API](../../api/index.md) und [MCP](../../mcp/index.md); `rent_index_lookup` nennt zu einem Tag den gültigen Satz und den letzten Index.

## Einstellungen

Unter **Einstellungen › Schweizer Register**, Block **Mietzins-Indizes**, legst du fest, wer an den Referenzzinssatz erinnert wird und wie oft sich der Landesindex aktualisiert (Standard wöchentlich). **Quellen › Aktualisierungen des Landesindex** zeigt jeden Lauf; **Jetzt aktualisieren** startet einen neuen.

## Rechte

| Rolle | Darf |
|---|---|
| **atrion User** | beide Listen ansehen |
| **atrion Administrator** | zusätzlich Werte von Hand erfassen, korrigieren und archivieren |
| **Administrator der Einstellungen** | beide Listen in der App **Schweizer Register** ansehen, Werte erfassen, korrigieren und archivieren, den Referenzzinssatz mit **Unverändert bestätigen** bestätigen, die Aktualisierung starten und die Einstellungen ändern |
