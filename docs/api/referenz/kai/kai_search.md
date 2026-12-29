---
description: "atrion API kai_search (POST /op/kai.search): Findet Textstellen zur Schweizer Immobilienbewirtschaftung im Fachwissen von Kai: Gesetze, Urteile, Behörden, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_search

`POST /api/atrion/v1/op/kai.search`

Findet Textstellen zur Schweizer Immobilienbewirtschaftung im Fachwissen von Kai: Gesetze, Urteile, Behörden, Lehrbücher und Artikel zu Miete, Stockwerkeigentum, Verwaltung, Bau und Bewertung. Jede Textstelle hat ein kurzes Zitat und ihre Quelle: Nenne die Quelle zu allem, was du daraus übernimmst.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `kai_search` |
| Recht | atrion_kai.group_kai |
| Art | lesend |
| Operation | `kai.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `limit` | integer |  | Höchste Anzahl Textstellen. |
| `text` | string | ja | Frage oder Wörter, in jeder Sprache. |
