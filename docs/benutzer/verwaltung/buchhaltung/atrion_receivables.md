---
modul: atrion_receivables
version: 20.0.1.0.0
quelle: 9f334892
description: "Die App Forderungen von atrion: Eröffnungssaldi der Mietparteien und Eigentümer je Mandat übernehmen, stornieren und nachschlagen."
---

# App Forderungen

Was Mietparteien und Eigentümer beim Start in atrion schulden oder zu viel bezahlt haben.

## Zweck

Wechselt ein Mandat zu atrion, bringt es offene Beträge aus der bisherigen Buchhaltung mit. Die App übernimmt sie in einer Buchung je Mandat: eine Zeile je Konto, mit Kontakt, Liegenschaft und, wenn es genau einer ist, dem Mietvertrag oder dem Stockwerkeigentum.

atrion stellt noch keine Mietzinse in Rechnung. Die Saldi bleiben darum, wie du sie übernommen hast, bis jemand darauf bucht.

## Installation

Die App gehört zu jeder Installation von atrion, du installierst sie nicht einzeln: Der Befehl `odoo atrion_setup` richtet sie ein, auch auf einer Instanz, die es schon gibt. Sie baut auf der App [Mietverträge](../mietvertraege/atrion_contracts.md) und der Buchhaltung von Odoo Enterprise auf.

## Funktionen

| Funktion | Wo |
|---|---|
| [Eröffnungssaldi](eroeffnungssaldi.md) | **Buchhaltung › Transaktionen › Eröffnungssaldi** |
| [Geschäftsjahr des Mandats](../mandate/mandat-anlegen.md#hinweise) | Feld **Geschäftsjahr endet im** im Mandat |

Angebundene Programme und KI-Assistenten arbeiten über die [atrion API](../../../api/index.md) und [MCP](../../../mcp/index.md) mit denselben Saldi, Regeln und Rechten.

## Einstellungen

Keine.

## Rechte

Eröffnungssaldi erfassen und stornieren Personen mit dem Recht **Buchhalter** in der Buchhaltung, bei den Mandaten, die sie sehen.
